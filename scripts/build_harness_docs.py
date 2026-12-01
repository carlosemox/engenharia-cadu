#!/usr/bin/env python3
"""Publish context policy and translated commands; no project data or execution."""
import hashlib
import html
from pathlib import Path
import re
from build_capabilities import render

ROOT = Path(__file__).resolve().parents[1]


def build_guide(folder, policy_name, command_name, titles):
    output = ROOT / 'docs' / folder
    output.mkdir(exist_ok=True)
    for lang, suffix, title, home in (
        ('pt-BR', '', titles[0], 'Central'),
        ('en', '.en', titles[1], 'Home'),
        ('es', '.es', titles[2], 'Inicio'),
    ):
        policy = f'politicas/{policy_name}{suffix}.md'
        command = f'comandos/{command_name}{suffix}.md'
        source = (ROOT / policy).read_text(encoding='utf-8')
        cmd = (ROOT / command).read_text(encoding='utf-8')
        body = re.search(r'```text\n([\s\S]*?)\n```', cmd)[1] + '\n'
        (ROOT / f'docs/comandos/{command_name}{suffix}.txt').write_text(body, encoding='utf-8')
        hashes = hashlib.sha256((source + cmd).encode()).hexdigest()
        page = f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; style-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'"><title>{title} | Engenharia Cadu</title><link rel="stylesheet" href="../assets/factory.css"></head><body><main data-source-sha256="{hashes}"><nav class="topbar"><a href="../index.html">{home}</a><span><a href="index.html">PT</a> · <a href="index.en.html">EN</a> · <a href="index.es.html">ES</a></span></nav><h1>{html.escape(title)}</h1>{render(source, Path(policy))}{render(cmd, Path(command))}</main></body></html>'''
        (output / f'index{suffix}.html').write_text(page, encoding='utf-8')


def build():
    build_guide('harness-guide', 'CONTEXTO_HARNESS_24H', 'PREPARAR_HARNESS',
                ('Contexto e harness de 24 horas', 'Context and a 24-hour harness', 'Contexto y harness de 24 horas'))
    build_guide('mike-homologacao', 'HOMOLOGACAO_MIKE', 'HOMOLOGAR_MIKE_P01',
                ('Homologação MIKE desde P01', 'MIKE qualification from P01', 'Homologación MIKE desde P01'))
    # Refresh existing command downloads while preserving the established format.
    for name in ('OPERAR_SUPERVISOR', 'REGULARIZAR_PROJETO', 'REVISAR_AGENTES_PROJETO'):
        for suffix in ('', '.en', '.es'):
            source = (ROOT / f'comandos/{name}{suffix}.md').read_text(encoding='utf-8')
            body = re.search(r'```text\n([\s\S]*?)\n```', source)[1] + '\n'
            (ROOT / f'docs/comandos/{name}{suffix}.txt').write_text(body, encoding='utf-8')
    print('Published PT/EN/ES context guide and command downloads; no runner activated.')


if __name__ == '__main__':
    build()
