"""Packet boundaries and recovery tests; no live worker/24-hour certification."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('prepare', ROOT / 'scripts/prepare_harness.py')
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)


class PreparationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        # Fixtures must not inherit CI/user Git LFS filters or other global
        # configuration. Production still inspects the full effective config.
        self.global_config = Path(self.temp.name) / 'gitconfig'
        self.global_config.write_text('')
        config_env = patch.dict(os.environ, {'GIT_CONFIG_GLOBAL': str(self.global_config),
                                            'GIT_CONFIG_NOSYSTEM': '1', 'GIT_CONFIG_COUNT': '0'})
        config_env.start()
        self.addCleanup(config_env.stop)
        self.root = Path(self.temp.name) / 'project'
        self.root.mkdir()
        for command in (['init', '-q'], ['config', 'user.name', 'Fixture'],
                        ['config', 'user.email', 'fixture@example.invalid']):
            self.git(*command)
        self.cfg = {'schema_version': 1, 'project_id': 'demo', 'task_id': 'T01',
                    'method_revision': 'a' * 40, 'stage': 'P13', 'language': 'en',
                    'context_budget_bytes': 24000,
                    'limits': {'run_seconds': 86400, 'task_seconds': 1800,
                               'checkpoint_seconds': 300, 'attempts': 3,
                               'no_progress_attempts': 2, 'workers': 1},
                    'sources': [{'id': 'core', 'path': 'project.md',
                                 'roles': sorted(h.REQUIRED), 'delivery': 'inline'}],
                    'runtime_evidence': {}}
        (self.root / 'project.md').write_text('Goal and acceptance\nDecisions and authority\n', encoding='utf-8')
        self.save()
        self.git('add', '.')
        self.git('commit', '-qm', 'fixture')
        self.output = Path(self.temp.name) / 'packet'

    def git(self, *args):
        return subprocess.run(['git', '-C', str(self.root), *args], check=True,
                              capture_output=True).stdout

    def save(self):
        (self.root / 'context.json').write_text(json.dumps(self.cfg), encoding='utf-8')

    def prepare(self):
        self.save()
        return h.prepare(self.root, 'context.json')

    def test_deterministic_metadata_without_invented_metrics(self):
        a = self.prepare()
        self.assertEqual(a, self.prepare())
        r = json.loads(a['preflight.json'])
        self.assertIsNone(r['tokens_input'])
        self.assertIsNone(r['cost_brl'])
        self.assertEqual(r['runtime_status'], 'NOT_VERIFIED')
        self.assertEqual(r['execution_status'], 'NOT_STARTED')

    def test_budget_never_silently_truncates(self):
        self.cfg['context_budget_bytes'] = 40
        with self.assertRaisesRegex(h.PreparationError, 'CONTEXT_BUDGET_EXCEEDED'):
            self.prepare()
        self.assertIn('Goal and acceptance', (self.root / 'project.md').read_text())

    def test_required_roles_cannot_be_reference_only(self):
        self.cfg['sources'][0]['delivery'] = 'reference'
        with self.assertRaisesRegex(h.PreparationError, 'MISSING_REQUIRED'):
            self.prepare()

    def test_reference_retrieval_and_nonselected_changes_invalidate(self):
        (self.root / 'large.md').write_text('first\nsecond\n')
        self.cfg['sources'].append({'id': 'ref', 'path': 'large.md', 'roles': ['reference'],
                                    'delivery': 'reference', 'lines': [1, 1]})
        a = self.prepare()
        self.assertNotIn('second', a['context.md'])
        h.write_packet(self.root, self.output, a)
        (self.root / 'large.md').write_text('first\nCHANGED\n')
        with self.assertRaisesRegex(h.PreparationError, 'STALE_OR_MODIFIED'):
            h.verify_packet(self.root, self.output, self.prepare())

    def test_uncommitted_source_change_with_same_status_invalidates(self):
        source = self.root / 'project.md'
        source.write_text('dirty A\n')
        a = self.prepare()
        h.write_packet(self.root, self.output, a)
        source.write_text('dirty B\n')
        b = self.prepare()
        self.assertEqual(json.loads(a['snapshot.json'])['git'], json.loads(b['snapshot.json'])['git'])
        with self.assertRaises(h.PreparationError):
            h.verify_packet(self.root, self.output, b)

    def test_modified_packet_cannot_pass(self):
        a = self.prepare()
        h.write_packet(self.root, self.output, a)
        h.verify_packet(self.root, self.output, a)
        (self.output / 'preflight.json').write_text('{"runtime_status":"READY"}')
        with self.assertRaises(h.PreparationError):
            h.verify_packet(self.root, self.output, a)

    def test_existing_output_and_project_are_preserved(self):
        a = self.prepare()
        before = (self.root / 'project.md').read_bytes()
        with self.assertRaisesRegex(h.PreparationError, 'OUTSIDE_PROJECT'):
            h.write_packet(self.root, self.root / 'packet', a)
        h.write_packet(self.root, self.output, a)
        with self.assertRaises(FileExistsError):
            h.write_packet(self.root, self.output, a)
        self.assertEqual(before, (self.root / 'project.md').read_bytes())

    def test_path_and_secret_boundaries(self):
        for path in ('../outside.md', '/tmp/file.md', 'C:/secret.md', '.env.example',
                     '.git/config', 'id_ed25519', 'docs/credentials.json', 'bad\npath'):
            with self.subTest(path=path), self.assertRaises(h.PreparationError):
                h.project_file(self.root, path)
        (self.root / 'project.md').write_text('api_key = synthetic_secret\n')
        with self.assertRaisesRegex(h.PreparationError, 'SENSITIVE'):
            self.prepare()

    def test_symlinks_are_rejected(self):
        link = self.root / 'linked.md'
        try:
            link.symlink_to(self.root / 'project.md')
        except OSError:
            self.skipTest('Symlink creation unavailable')
        with self.assertRaisesRegex(h.PreparationError, 'SYMLINK'):
            h.project_file(self.root, 'linked.md')

    def test_duplicate_sources_and_invalid_ranges(self):
        self.cfg['sources'].append({**self.cfg['sources'][0], 'id': 'second'})
        with self.assertRaisesRegex(h.PreparationError, 'DUPLICATE_SOURCE_PATH'):
            self.prepare()
        self.cfg['sources'].pop()
        for span in ([0, 1], [1, 99], [2, 1], [True, 2]):
            self.cfg['sources'][0]['lines'] = span
            with self.subTest(span=span), self.assertRaises(h.PreparationError):
                self.prepare()

    def test_invalid_limits_and_method_revision(self):
        for key, value in [('run_seconds', 86401), ('workers', 2), ('attempts', True),
                           ('checkpoint_seconds', 1801), ('no_progress_attempts', 3)]:
            old = self.cfg['limits'][key]
            self.cfg['limits'][key] = value
            with self.subTest(key=key), self.assertRaises(h.PreparationError):
                self.prepare()
            self.cfg['limits'][key] = old
        self.cfg['method_revision'] = 'main'
        with self.assertRaisesRegex(h.PreparationError, 'PIN_METHOD'):
            self.prepare()

    def test_receipt_presence_never_certifies_runtime(self):
        self.cfg['sources'][0]['roles'].append('evidence')
        self.cfg['runtime_evidence'] = {c: 'core' for c in h.CONTROLS}
        r = json.loads(self.prepare()['preflight.json'])
        self.assertTrue(all(c['status'] == 'REFERENCED' for c in r['controls'].values()))
        self.assertEqual(r['runtime_status'], 'NOT_VERIFIED')
        self.cfg['runtime_evidence']['host'] = 'missing'
        with self.assertRaises(h.PreparationError):
            self.prepare()

    def test_source_changes_during_read_block(self):
        read = h.read_bytes
        count = 0
        def racing(path, maximum):
            nonlocal count
            data = read(path, maximum)
            if path.name == 'project.md':
                count += 1
                if count == 1:
                    path.write_text('changed during preparation\n')
            return data
        with patch.object(h, 'read_bytes', racing), self.assertRaisesRegex(h.PreparationError, 'SOURCE_CHANGED'):
            self.prepare()

    def test_cli_check_neither_writes_nor_prints_source(self):
        before = self.git('status', '--porcelain=v1')
        result = subprocess.run([sys.executable, str(ROOT / 'scripts/prepare_harness.py'),
                                 '--project', str(self.root), '--config', 'context.json', '--check'],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn('Goal and acceptance', result.stdout)
        self.assertEqual(before, self.git('status', '--porcelain=v1'))
        self.assertFalse(self.output.exists())

    def test_stage_coverage_and_inactive_template(self):
        stages = json.loads((ROOT / 'orquestracao/harness-stages.json').read_text())['stages']
        self.assertEqual(set(stages), {f'P{i:02}' for i in range(31)})
        for stage, labels in stages.items():
            self.assertEqual(set(labels), {'pt', 'en', 'es'})
            self.assertIn(labels['pt'], (ROOT / 'p' / f'{stage}.md').read_text())
        template = json.loads((ROOT / 'templates/HARNESS_CONTEXT.example.json').read_text())
        self.assertNotRegex(template['method_revision'], r'^[a-f0-9]{40}$')

    def test_git_filters_cannot_execute_in_any_mode(self):
        packet = self.prepare()
        h.write_packet(self.root, self.output, packet)
        (self.root / '.gitattributes').write_text('project.md filter=probe\n')
        self.git('add', '.gitattributes')
        self.git('commit', '-qm', 'fixture attributes')
        source = self.root / 'project.md'
        source.write_text(source.read_text().replace('Goal', 'Task'))  # same size
        stat = source.stat()
        os.utime(source, ns=(stat.st_atime_ns, stat.st_mtime_ns + 2_000_000_000))
        for driver in ('clean', 'process'):
            with self.subTest(driver=driver):
                self.git('config', f'filter.probe.{driver}', 'echo executed > FILTER_EXECUTED; cat')
                try:
                    for mode in (['--check'], ['--out', str(self.output.parent / 'new-packet')],
                                 ['--verify', str(self.output)]):
                        result = subprocess.run([sys.executable, str(ROOT / 'scripts/prepare_harness.py'),
                                                 '--project', str(self.root), '--config', 'context.json', *mode],
                                                capture_output=True, text=True)
                        self.assertNotEqual(result.returncode, 0)
                        self.assertIn('GIT_EXECUTABLE_FILTER_NOT_ALLOWED', result.stdout + result.stderr)
                        self.assertFalse((self.root / 'FILTER_EXECUTED').exists())
                finally:
                    self.git('config', '--unset', f'filter.probe.{driver}')
        self.assertFalse((self.output.parent / 'new-packet').exists())

    def test_global_filter_is_also_rejected(self):
        self.global_config.write_text('[filter "global-probe"]\n\tclean = cat\n')
        with self.assertRaisesRegex(h.PreparationError, 'GIT_EXECUTABLE_FILTER_NOT_ALLOWED'):
            self.prepare()


if __name__ == '__main__':
    unittest.main()
