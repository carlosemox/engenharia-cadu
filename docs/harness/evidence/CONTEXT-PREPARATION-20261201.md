# Contexto e preparação incremental — recibo v3.2.0

Data: 2026-12-01 (America/Sao_Paulo). Base: `8d8ad0787f2b25ef0436f42963c661630d26e246`.
Ambiente de validação: workspace Linux hospedado. A estação informada do usuário é Windows; não foi acessada por este ensaio.

## Entrega

- Política e comando de preparação equivalentes em português, inglês e espanhol; páginas e downloads estáticos.
- P00–P30 com contribuição incremental para continuidade, sem recriar fila ou controlador do projeto.
- Pacote de contexto com fontes explícitas, orçamento em bytes sem truncamento, hashes e invalidação.
- Checkpoint, contrato de tarefa/missão, evidências e métricas desconhecidas preservadas como desconhecidas.
- Script padrão Python/Git sem modelos, tarefas do projeto, hooks instalados ou scheduler. Rejeita filtros Git executáveis antes de consultar status.

## Validação local

- `python3 -m unittest discover -s tests -q`: **227 PASS**, incluindo 17 testes do preparador.
- `node tests/test_factory_client.cjs`: **PASS**, DOM simulado; não é ensaio de navegador.
- `python3 scripts/supervisor.py --check`: **PASS**, READ_ONLY_PLANNER, execução NOT_STARTED.
- `python3 scripts/validate.py`: **PASS**, 31 prompts, 71 páginas HTML e 2.907 links locais.
- `git diff --check`: **PASS**.
- Geradores executados: sync_prompts, build_story, organize_guides, build_factory, build_harness_docs.

Revisão independente somente leitura: inicialmente bloqueou a consulta de estado Git por possível execução de filtros clean/process. Correção aplicada: inspeção dos nomes de configuração efetiva e rejeição antes de status. Regressão cobre check/out/verify, ambos os filtros e ausência de marcador de execução. Revisor encerrou P1 e aprovou o preparador no escopo revisado; não reexecutou testes.

A primeira CI remota detectou configuração global de filtros no runner, herdada indevidamente pelos fixtures. Os testes agora isolam a configuração global/sistema em arquivo temporário; um teste dedicado confirma que a ferramenta de produção continua rejeitando filtros globais. Nenhuma configuração do runner ou do usuário é removida.

## Limites da evidência

Não houve ensaio em Windows, inspeção/ativação de MIKE ou VPS, execução contínua de 24 horas, chamada de modelo, benchmark de tokens, homologação de agentes externos ou certificação de disponibilidade. Os 24.000 bytes são limite editorial proposto, não contagem de tokens faturados. Os limites declarados precisam ser impostos pelo controlador real. Presença de referência de evidência não significa evidência aprovada.

CI remota e publicação devem ser verificadas no PR/commit correspondente; este recibo registra o candidato local antes da publicação. Aprovação da ferramenta não equivale à autorização ou prontidão de qualquer runner de projeto.
