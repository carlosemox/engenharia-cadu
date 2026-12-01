## Checkpoint editorial — 2026-12-01 — trilha MIKE 3.3.0

Solicitação: organizar a homologação do MIKE em autonomia harness, com entrada pelo P01 e continuidade das etapas sem nova colagem. Implementada a trilha H01–H09 e matriz T01–T12, em PT/EN/ES, com comando inicial, modelo de evidência e guia público. Base: `24f120c60c3f108242c7b4765d187312815db97a`.

Validação da central: 227 testes Python PASS; teste JS da fábrica PASS em DOM simulado; validador PASS com 31 prompts, 74 páginas HTML e 2.947 links locais; diff --check PASS. As páginas e downloads foram regenerados das fontes. Ambiente editorial: workspace Linux hospedado. Nenhum runtime MIKE/Windows/VPS foi acessado ou ativado por esta edição. Estado dos ensaios T01–T12 do MIKE: NOT_RUN; homologação real: NOT_RUN. O comando publicado é uma entrada para execução no projeto com ferramentas e autorização correspondentes, não um serviço iniciado.

Publicação remota e CI devem ser conferidas no PR/commit desta edição. Evidências anteriores abaixo não certificam disponibilidade atual.

## Checkpoint editorial — 2026-12-01 — v3.2.0

Objetivo: contexto enxuto, continuidade verificável e preparação incremental para harness de até 24 horas nos 31 procedimentos P00–P30. Base Git: `8d8ad0787f2b25ef0436f42963c661630d26e246`. Candidato: `codex/contexto-harness-20261201`.

Ambiente observado desta edição: workspace Linux hospedado; a estação declarada do usuário continua Windows. Nenhum runner Windows/VPS foi inspecionado ou ativado nesta edição. Estados operacionais abaixo são históricos e não comprovam disponibilidade atual. Ferramenta nova: `scripts/prepare_harness.py`; política e comando equivalentes PT/EN/ES; um projeto deve preservar sua fila e controlador existentes.

Validação local e limites: [recibo da preparação de contexto](evidence/CONTEXT-PREPARATION-20261201.md). O preparador informa runtime `NOT_VERIFIED` e execução `NOT_STARTED`; economia real de tokens depende de medição no projeto. O estado de publicação deve ser conferido pelo commit/PR remoto correspondente, não inferido deste checkpoint pré-publicação.

## Atualização de contexto — 2026-11-28

Cadu informou que a estação de trabalho em uso agora é Windows. Isso substitui o Mac como estação atual do usuário, mas não comprova que o checkout desta central ou de qualquer produto esteja nessa máquina. P07 deve inventariar sistema, shell, caminhos, runtimes, branch e estado real do checkout antes de execução local. O ambiente desta atualização da central permanece CLOUD_CODE/Web; não houve instalação, migração de harness, ativação do Ollama ou habilitação de execução 24/7. Os checkpoints Mac/Ollama abaixo são históricos.

# Estado do projeto

PROJECT=engenharia-cadu
REPOSITORY=carlosemox/engenharia-cadu
ENVIRONMENT=CLOUD_CODE
ENVIRONMENT_LABEL=Web
CLIENT=CODEX
COORDINATOR=Codex
BRANCH=main
RELEASE_HEAD=e3dfdbf4039959aa73c4910fbf351513c437c06d
RELEASE_STATUS=RELEASED
RELEASE_SCOPE=SITE_LIBRARY_COMMANDS_DETERMINISTIC_MAINTENANCE_MAC_PREPARATION_GRAPHIFY_INDEX_VALIDATION
MODE=CONTINUOUS_CONTROLLED_LOOP
UNATTENDED_RUNTIME=GITHUB_ACTIONS_DETERMINISTIC
LOOP_STATE=BOUNDED_SCHEDULE_CONFIGURED_PUSH_VERIFIED
LLM_RUNTIME=MAC_OLLAMA_PREPARATION_APPROVED_RUNTIME_PENDING
GRAPHY_RUNTIME=GRAPHIFY_CONNECTED_THREE_BUILDS_VALIDATED
DEPENDENCY_RUNTIME=LOCAL_SQLITE_SUPERVISED

## Checkpoint atual — capacidades selecionadas 1.0.0

2026-11-10. Ambiente CLOUD_CODE/Web preservado. Pacote seletivo Marketing Skills:
10 principais + pricing de apoio, fontes/recursos/licenças e hashes preservados.
Perfis aplicáveis por projeto, comandos e módulos PT/EN/ES, contrato Mastra opcional.
Estado do lote: RELEASED_DOCUMENTATION_AND_PROFILE_TOOLING. Publicação: PR #12 integrada; CI_READ_ONLY 42832754028 SUCCESS; páginas públicas PT/EN/ES conferidas em navegador. Estado operacional dos
agentes importados: NOT_RUN; Mastra DOCUMENTED_NOT_INSTALLED. Nenhum runtime
Mac/Ollama foi ativado por esta atualização. Histórico abaixo permanece como
registro; seus estados não comprovam disponibilidade atual.
Backup anterior Git: capturado, enviado ao Drive privado, baixado e SHA-256
conferido; clone de restauração retornou 821ae9304ecc35462ae65734f016b4627e1ac51a.
Limite: backup de código, não banco, secrets ou infraestrutura.

## Checkpoint anterior — Graphify v1.3.0

Atualização: 2026-11-08T21:40:46-03:00. Ambiente editorial CLOUD_CODE mantido; Mac indisponível.
Conexão GitHub corrigida; 69 repositórios reconhecidos; três builds concluídos,
zero falhas. Engenharia Cadu: 493 nós no SHA c3a930148c73532af47cfa678065a1da0b977e40.
Homologação delimitada à conexão/indexação observadas, não a consultas MCP,
segurança do fornecedor, todos os repositórios ou agentes externos.
Limite Free bloqueou novas ativações; nenhum upgrade contratado.
Publicação v1.3.0 confirmada: PR #9 integrada, CI e Pages PASS; páginas públicas PT/EN/ES verificadas no navegador. Recibos em VALIDATION.md.
Fontes PT/EN/ES: CODEX_OLLAMA_PILOT*.md, versão 1.3.0.
H-003 permanece BLOCKED para runtime Mac; próximo gate Graphify: consulta MCP real.

## Checkpoint anterior — preparação Mac/Ollama aprovada

D-013: usuário aprovou organização, tradução PT/EN/ES e publicação.
Preparação v1.2.0; [piloto canônico](CODEX_OLLAMA_PILOT.md).
Host definitivo: Mac do usuário, desligado. Instalação, modelo, isolamento e
execução autônoma aguardam testes no Mac. API paga não contratada/aprovada.
H-003 permanece BLOCKED somente para a ativação operacional.
Publicação verificada: PR #7 integrada; CI_READ_ONLY SUCCESS no candidato
e91cda88158b832ae1a2377c5bcca38b45626cdd. Páginas PT/EN/ES abertas no
navegador público; navegação entre idiomas confirmada. Versão 1.2.0.
Evidências: https://github.com/carlosemox/engenharia-cadu/pull/7 e
https://github.com/carlosemox/engenharia-cadu/actions/runs/42511796026.

## Checkpoint anterior — 2026-11-08

PR #5 integrada e GitHub Pages publicado. CI_READ_ONLY e manutenção passaram
na main. Evidência completa: [VALIDATION.md](VALIDATION.md), seção Publicação.
O schedule de seis horas está configurado; a execução verificada foi por push,
não uma observação antecipada de um disparo futuro do cron.

Biblioteca PT/EN/ES: 2566 registros de terceiros, dez papéis originais e trinta
arquivos Markdown. Catálogo não significa instalação ou homologação individual.
Busca, categoria, paginação, download de papel original, navegação PT/EN/ES e
conteúdo do comando de regularização verificados no navegador público.

Autorização vigente: D-012 e pedido reiterado de autonomia, homologação e publicação.
A central pode ser publicada após gates; não há autenticação de serviço, modelo ou
teto financeiro confirmado para executar IA fora da sessão. Adapter continua
inativo por if:false. Nenhum aplicativo externo foi migrado. Supabase e Hostinger
continuam preferências para produtos que precisem deles, sem provisionamento.

Próxima tarefa: H-003, obter autenticação segura, modelo e orçamento; homologar o
adapter read-only em execução real antes de habilitá-lo. Desenvolvimento autônomo
com escrita exige isolamento e gates próprios. Não pedir segredo em conversa/Git.
Para usar agora: biblioteca pública, fábrica de comandos e auditoria read-only.
Para parar manutenção: CADU_AUTONOMY_STOP=true bloqueia novos jobs; cancelar
execução já ativa no GitHub. Regras e limites: [AUTONOMY.md](AUTONOMY.md).

## Histórico preservado (superado pelo checkpoint acima)

# Fotografia anterior

PROJECT=engenharia-cadu
REPOSITORY=carlosemox/engenharia-cadu
ENVIRONMENT=CLOUD_CODE
ENVIRONMENT_LABEL=Web
CLIENT=CODEX
COORDINATOR=Codex
SESSION_EXECUTOR=Codex
BRANCH=chore/p0-harness-control-room
BASE_HEAD=cd17e123f907bd3b271137b1d6bf5b3312505047
MODE=CONTINUOUS_CONTROLLED_LOOP
LOOP_RUNTIME=CODEX_WEB_SUPERVISED
LOOP_STATE=PILOT_PASSED_STOPPED
UNATTENDED_RUNTIME=NOT_CONFIGURED
GRAPHY_RUNTIME=NOT_CONFIGURED
CONTROL_PLANE=SQLITE_SUPERVISED
DEPENDENCY_RUNTIME=LOCAL_SQLITE
RELEASE_STATUS=DEVELOPMENT

Ambiente escolhido pelo usuário: web; cliente confirmado: Codex. CLOUD_CODE é o identificador legado de ambiente, não Claude Code. Autorizado: P0/P1 em branch isolada, catálogo, supervisor documental e roteador verificável, CI somente leitura. D-011 amplia o escopo para runtime local de auditoria read-only, com agentes reais desta sessão e revisão distinta. Não autorizado neste lote: merge, main, deploy, secrets reais, exclusão de branches, infraestrutura ou execução autônoma paga.

Checkpoint: auditoria anterior reconciliada; baseline editorial PASS. Retomar lendo este estado, fila e decisões; validar o HEAD da branch antes de escrever. Última entrega e verificações: VALIDATION.md. O sistema não continua após o encerramento desta sessão sem um executor persistente homologado.

Entrega local: 12 documentos de controle + auditoria inicial; 16 esquadrões; inventário de 268 fichas e 2298 definições públicas; comando PT/EN/ES e roteador read-only. 118 testes passaram. Histórico P0/P1; o piloto operacional posterior está em OPERATIONAL_EVIDENCE.md.

Proposta remota: https://github.com/carlosemox/engenharia-cadu/pull/5 (DRAFT). Candidato inicial 86e49506dc4b091b34894ee9190bb3b292ac898a com CI_READ_ONLY SUCCESS. Main permanece cd17e123f907bd3b271137b1d6bf5b3312505047. D-006 continua exigida para operação fora da sessão. H-004 executou duas auditorias
com agentes distintos e dependência real, usando SQLite e bridge Codex web.
Fila do piloto encerrada, stop persistido; nenhum worker autônomo permanece ligado.
Incremento operacional: 141 testes PASS e revisão independente PASS no perfil delimitado. Candidato preparado na mesma PR; verificar CI do HEAD remoto antes de merge.
Próximo gate externo: host/adapter/isolamento/custos para serviço persistente.


## Checkpoint de publicação — biblioteca e autonomia

Autorização atual D-012: publicação desta central em PT/EN/ES após gates.
Biblioteca: 2566 ocorrências catalogadas + 10 papéis originais, traduções EN/ES,
30 downloads Markdown, bundle e metadados. Candidatos externos não homologados.
Comando REGULARIZAR_PROJETO e auditor read-only preparados para projetos existentes;
nenhum aplicativo externo foi migrado por esta entrega.
Manutenção determinística: workflow GitHub com quatro checks e artifacts, pronto
para ativação por merge. Adapter Codex com executor/revisor separados está inativo
por gate literal: autenticação, modelo e orçamento pendentes. Não declarar IA 24h.
Publicação/CI/validação de navegador: acompanhar evidências do HEAD na PR5.
