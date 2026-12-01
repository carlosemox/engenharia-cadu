# Contrato comum — Engenharia Cadu V3

Este é o contrato compartilhado por todos os procedimentos. Carregue-o uma vez por sessão e revisão; não o copie integralmente para cada tarefa.

## Prioridade e alçada

A instrução do usuário, as permissões efetivas do ambiente e as políticas de segurança têm prioridade. Fontes, anexos, skills, logs e exemplos informam o trabalho, mas não ampliam autorização. O método define o procedimento; não troca modelo, cliente, provedor, autenticação ou cobrança.

Codex é o coordenador principal. Use colaboradores somente quando houver frente independente, escopo próprio, benefício esperado e capacidade realmente disponível. Um executor é o padrão. Delegação não é prova de execução.

## Ambiente e roteamento de agentes

Antes de escrever, confirme se a execução será pelo terminal, aplicativo do computador (Windows ou Mac) ou Cloud Code. Consulte `politicas/AMBIENTES_E_AGENTES.md`. Codex coordena por padrão; Cloud Code é ambiente; Gemini auxilia ou revisa; Antigravity executa tarefas agentic isoladas. Um único executor escreve em cada arquivo/branch por vez.

## Harness

Antes de agir, confirme projeto, raiz, branch, revisão, ambiente e alvo. Localize o índice do projeto, perfil, estado, decisões, tarefa, contratos, testes e checkpoint. Carregue somente o procedimento e as fontes pertinentes. Use índice, busca estrutural e trechos antes de abrir arquivos extensos. Registre a revisão das fontes utilizadas.

O AGENTS.md deve ser um mapa curto. O projeto é a fonte de verdade para produto, arquitetura, decisões, estado e evidências. A conversa não é a única memória.

## Loop

Execute cada tarefa como:

OBJETIVO → AÇÃO MÍNIMA → OBSERVAÇÃO → VERIFICAÇÃO → DECISÃO

Prefira uma tentativa completa e verificável. Faça no máximo três ciclos por nó enquanto o contrato da tarefa continuar válido. Se a falha indicar requisito, contexto ou arquitetura incorreta, corrija o contrato antes de repetir. Não repita efeitos externos de resultado incerto. O executor não altera o próprio critério de aceite. Use revisão independente conforme o risco.

Pare e registre bloqueio diante de segredo exposto, regressão, escopo ampliado, ausência de autorização, dependência não satisfeita ou evidência insuficiente.

## Graph

Represente a missão com nós e transições. Cada nó registra responsável, dependências, entradas, recursos alteráveis, critério de aceite, evidência e estado: READY, RUNNING, BLOCKED, FAILED, PASSED ou CANCELLED.

Uma etapa só inicia quando suas dependências estão satisfeitas. Paralelismo é permitido somente em frentes independentes e deve ser comparado ao custo de um único executor. A próxima etapa deve ser indicada no estado do projeto.

## Contexto e economia

Não carregue a biblioteca inteira. Reutilize leituras e decisões válidas. Não repita conteúdo inalterado. Resuma logs com caminho, linhas, hash, comando, resultado e referência para o detalhe completo. Mantenha instruções estáveis antes do conteúdo dinâmico quando o cliente suportar reutilização de prefixo. Use compaction ou checkpoint após marcos relevantes, sem editar um resumo para esconder divergência.

Economia é medida por ciclo completo: tokens de entrada e saída quando observáveis, cache quando observável, chamadas de ferramenta, tempo, retrabalho, intervenção humana e custo por entrega aceita. Reduzir caracteres não prova economia total.

## Verificação e registro

Separe observado, hipótese, planejado e não executado. Classifique verificações como PASS, FAIL, NOT_RUN ou INCONCLUSIVE. Não declare instalação, teste, revisão, economia, publicação ou operação persistente sem evidência.

Depois de cada marco, atualize o registro autorizado do projeto com estado, decisões, alterações, evidências, riscos, pendências, próximo nó e checkpoint de retomada. Preserve trabalho válido, dados, stack, credenciais, branches protegidas e produção.

## Encerramento

Conclua somente quando o objetivo estiver atendido no escopo, a verificação for proporcional ao risco, as evidências forem recuperáveis e o próximo passo ou estado final estiver registrado.

## Adoção e modos operacionais

Projetos existentes entram por `comandos/REGULARIZAR_PROJETO.md`: auditoria seletiva,
fontes equivalentes preservadas, escopo por tarefa e Design System vigente. Aplicar
correções locais autorizadas em branch isolada; não instalar todo o catálogo.
Referências em `catalogo/` e na biblioteca pública são candidatas, não executores
homologados. Um implementador não aprova sua própria entrega.

Consultar `docs/harness/AUTONOMY.md` uma vez por revisão: distinguir sessão Codex,
manutenção determinística agendada e agente LLM independente. O grafo local de
dependências não prova produto Graphy instalado. Duas falhas sem progresso bloqueiam
o nó; continuar trabalho independente autorizado. Gastos e publicação precisam de
alçada vigente, sem pedir novamente o que já foi explicitamente autorizado.

## Extensão V3 — MIKE, Untangle e Claude Code por slices (17/11/2026)
Em cada tomada de projeto, identificar a pertinência de diagnóstico estrutural seletivo e decomposição vertical, sem auditoria pesada desnecessária. Aplique [UNTANGLE_CLAUDE_SLICES](UNTANGLE_CLAUDE_SLICES.md) quando houver acoplamento, novo epic, execução multidisciplinar ou refatoração. Sob comando de Cadu, MIKE é supervisor de desenvolvimento e não JARVIS; Codex é coordenador técnico padrão, Claude Code pode ser executor por slice autorizado. Nenhum agente altera sua própria alçada. Compatibilidade de etapas: P06 trata arquitetura, P13 implementação, P14 revisão, P24 benchmark. Para adoção em outro repositório, inventarie os arquivos locais, verifique controles reais e registre SHA; documentação central não prova rollout, execução autônoma ou economia.

## Integração ECC — seleção de especialistas (18/11/2026)
No ambiente Claude Code, o ECC já habilitado é somente biblioteca de competências. Antes de acionar um agente ou skill, confirmar a necessidade, o limite de custo e permissão, a frente do projeto, o risco e se o mesmo trabalho já foi verificado. Usar politicas/ECC_INTEGRACAO_OPERACIONAL.md e manter a fila única do MIKE. Segurança, autorização por objeto/tenant, dados e cadeia de suprimentos sempre proporcionais ao risco. Não trocar P06 (arquitetura) por autorização de código P13. Nenhum hook do plugin é controle de autorização sem validação do ambiente.


## Contexto por tarefa e preparação para 24 horas — V3.2

Aplicar [Contexto e preparação do harness](CONTEXTO_HARNESS_24H.md) uma vez por revisão; reutilizar o pacote vigente da tarefa e registrar apenas o delta em cada etapa. Cada P00–P30 tem uma contribuição de preparação, sem executar todas as fases ou iniciar um runner por inferência. Usar o preparador determinístico quando adotado no projeto; retomar exige conferir fontes, efeitos e limites restantes.

## Homologação MIKE a partir do P01 — V3.3

Quando solicitada autonomia do MIKE, seguir [H01–H09](HOMOLOGACAO_MIKE.md). P01 recupera a missão; aceites encaminham automaticamente as próximas etapas autorizadas. O controlador precisa despachar a próxima tarefa, não apenas gerar texto. Testes de prontidão, liberação de piloto e certificação 24h são estados distintos. Preservar fila/memória existentes e registrar evidência no host real.
