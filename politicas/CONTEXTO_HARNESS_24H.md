# Contexto por tarefa e preparação contínua do harness

Versão 3.2.0 · 01/12/2026 · [English](CONTEXTO_HARNESS_24H.en.md) · [Español](CONTEXTO_HARNESS_24H.es.md)

Aplicar a todos os comandos. O objetivo é reduzir redescoberta, repetições e erros por entrega aceita. Cada etapa deixa o projeto mais preparado para a próxima execução. Duração de 24 horas é um teto de missão autorizado, nunca obrigação de ocupar tempo ou garantia de perfeição. Preparar contexto não inicia nem comprova um serviço persistente.

## Fluxo único

`RECUPERAR → SELECIONAR → CONTRATAR → EXECUTAR → VERIFICAR → REGISTRAR DELTA → PRÓXIMO NÓ`

1. Recuperar intenção, autorização vigente, índice, estado e fila existentes. Confirmar host observado: Windows nativo, WSL, container ou remoto. Reutilizar decisões válidas; perguntar somente o que falta e altera a ação. Não redescobrir o projeto inteiro por mudança de sessão.
2. Escolher uma tarefa elegível por dependências e aceite. Fixar SHA do método, fontes relevantes, recursos alteráveis e limites. Solicitação isolada continua isolada. Análise, entrevista e pesquisa preparam o harness sem iniciar execução de código.
3. Entregar ao executor um pacote curto: objetivo, requisito, aceite, autorização, estado, decisões pertinentes e referências. Bibliotecas, logs completos e histórico permanecem recuperáveis fora do contexto inicial.
4. Executar, observar e verificar o menor incremento útil. Corrigir a causa sustentada por evidência; registrar hipótese quando incerta. Resultado do modelo não equivale a aceite. Aplicar revisão proporcional ao risco.
5. Registrar somente o delta, evidência, consumo observado e próxima tarefa na fila canônica. Atualizar os documentos afetados pelo trabalho realizado. Próximo nó elegível e autorizado continua sem nova colagem; bloqueio só impede dependentes. Fim do escopo encerra a missão.

## Documentação com uma fonte responsável

| Papel | Conteúdo e recuperação |
| --- | --- |
| Índice curto / AGENTS | Onde estão perfil, requisitos, arquitetura, tarefas, decisões e evidências; comandos de trabalho. |
| Produto | Briefing, PRD, fluxos e critérios de aceite com IDs; carregar os requisitos da tarefa. |
| Arquitetura | TRD, contratos, fronteiras e ADRs pertinentes; conferir chamadores e efeitos compartilhados. |
| Estado | Resultado atual, HEAD, alterações locais, bloqueios e próxima ação; sem transcrição. |
| Tarefa e autorização | Objetivo verificável, arquivos/recursos, dependências, operações permitidas, dono, limites e revisão. |
| Checkpoint | Delta, evidências, recursos, efeitos externos incertos e limites restantes. |
| Evidência / aprendizado | Logs integrais privados; resumo com comando, resultado, versão e referência. Lição candidata exige evidência, escopo e condição de invalidação. |

Mapear documentos equivalentes já existentes. Uma fonte pode cumprir vários papéis; não duplicar PRD, estado, banco ou fila. O catálogo [harness-stages.json](../orquestracao/harness-stages.json) especifica o registro que cada P00–P30 deixa para a continuidade; ele não é uma segunda fila nem impõe execução sequencial de todas as fases.

## Contexto e economia

- Camada estável: instruções e revisão do método, lidas uma vez enquanto válidas na sessão. Camada do projeto: índice e decisões atuais. Camada dinâmica: tarefa e delta. Detalhes: trechos e arquivos sob demanda. Um novo worker recebe instruções suficientes; não se presume memória/cache compartilhado.
- Buscar nomes, símbolos e referências antes de abrir arquivos inteiros. Ler consumidores e contratos quando o risco exigir. Dar prioridade a fonte canônica e evidência atual; conflito material exige conciliação.
- O preparador usa meta inicial ajustável de **24.000 bytes**, sem converter bytes em tokens faturados. O limite se aplica ao pacote gerado, não a todo o contexto do modelo. Excesso exige dividir tarefa, selecionar trechos ou ampliar limite com justificativa; nunca truncar silenciosamente requisito, erro ou aceite.
- Reutilização exige conferir hashes, HEAD, estado Git e validade das decisões. O snapshot cobre arquivos selecionados e o estado Git; não comprova todo o checkout, banco ou serviço. Alteração de conteúdo selecionado, mesmo não commitada, invalida o pacote.
- Relatórios concisos apontam para logs completos. Scripts fazem busca, parsing, checks e espera sem chamada LLM por polling. Fila vazia usa evento ou backoff com limite; não invoca IA só para dizer que está idle.
- Medir input/output/cache/custo com a semântica do cliente, incluindo revisão, falhas, preparação e retomadas. Ausente = null/NOT_OBSERVED. Comparar baseline e candidato com mesmo aceite em P24; menos bytes é apenas redução do pacote, não economia monetária comprovada.

## Preparador determinístico

`scripts/prepare_harness.py` usa Python 3.10+ e Git. Não executa comandos do projeto, chama modelo, instala hooks, agenda tarefas ou cria fila. Revisar o script na cópia fixada do método. Adaptar [HARNESS_CONTEXT.example.json](../templates/HARNESS_CONTEXT.example.json) para os caminhos observados do projeto; o placeholder de SHA torna o exemplo inativo. Os limites são configurações propostas, a validar na missão.

Antes de consultar o estado Git, o preparador bloqueia configurações efetivas `filter.*.clean` e `filter.*.process`, pois essas consultas podem executar filtros. Não remover a configuração do projeto para contornar o bloqueio; usar uma cópia isolada e revisada. O host e o checkout devem permanecer estáveis durante a leitura.

```text
python scripts/prepare_harness.py --project "RAIZ_REAL_DO_PROJETO" --config "docs/harness-context.json" --check
python scripts/prepare_harness.py --project "RAIZ_REAL_DO_PROJETO" --config "docs/harness-context.json" --out "PASTA_PRIVADA_NOVA_FORA_DO_PROJETO"
python scripts/prepare_harness.py --project "RAIZ_REAL_DO_PROJETO" --config "docs/harness-context.json" --verify "PASTA_PRIVADA_DO_PACOTE"
```

Os comandos são executados a partir do checkout do método. `--check` lê e imprime metadados; `--out` escreve somente uma pasta nova fora do projeto; `--verify` compara pacote e fontes atuais sem escrita. Saída: `context.md`, `snapshot.json`, `preflight.json`. Nenhum arquivo existente é sobrescrito. A pasta pai privada precisa existir. Proteger ACLs no Windows; permissões Unix do script não substituem ACLs nem criptografia.

Selecionar apenas arquivos UTF-8 explícitos, com `roles`, `delivery: inline|reference` e `lines: [início,fim]` opcional. Índice, estado, tarefa, autorização e decisões pertinentes precisam estar inline; um único arquivo pode cumprir vários papéis. Sem decisão anterior, registrar isso no documento. Referências mantêm hash do arquivo completo. Caminhos absolutos, travessia, symlinks, arquivos típicos de credenciais e padrões conhecidos de segredo são rejeitados. A filtragem é parcial: o coordenador deve revisar o pacote e manter dados privados no projeto. Nunca publicar pacotes de clientes nesta central.

Erros e alterações durante a leitura bloqueiam a geração. Hash não é assinatura nem lock: usar snapshot isolado ou janela sem escritores ao gerar, verificar e entregar; o runner precisa controlar exclusão real. Regerar em pasta nova após mudança autorizada. O consumidor recebe o pacote validado e o procedimento da fase na revisão fixada, não toda a biblioteca.

## Prontidão de 24 horas

O relatório sempre mantém `runtime_status=NOT_VERIFIED` e `execution_status=NOT_STARTED`: o preparador não consulta nem ativa runners externos. Recibos podem ser `REFERENCED` ou `MISSING`; presença de um arquivo não prova a veracidade ou vigência do seu conteúdo.

Antes de P17 ativar uma missão, o controlador responsável verifica evidências atuais do mesmo host, versão, projeto e perfil:

| Controle | Evidência necessária |
| --- | --- |
| Host e adapter/auth | Persistência, disponibilidade do cliente autenticado e execução/retomada não interativas; modalidade já autorizada, sem segredo no pacote. |
| Isolamento | Workspace e permissões delimitados; separar recursos compartilhados, dados e produção. |
| Fila/propriedade | Fila única existente, claim atômico, lease/heartbeat e fencing ou parada comprovada do writer anterior. |
| Parada e recuperação | Pausa efetiva antes de novos efeitos; crash/restart recupera estado e prazo sem duplicar trabalho. |
| Orçamento | Deadline absoluto e limites de tarefas/tentativas/consumo efetivamente impostos. API paga exige teto financeiro aplicável; duração não substitui custo. |
| Revisão | Aceite e evidência do candidato; reviewer conforme risco; executor não redefine aprovação. |
| Efeitos externos | Registro de intenção, ID/idempotência, reconciliação de resultado incerto antes de retry. |
| Backup | Cobertura e restauração pertinente; checkpoint não é backup de banco/secrets. |

Padrões propostos para o primeiro perfil: 1 writer, missão até 86.400 s, tarefa até 1.800 s, checkpoint até 300 s, no máximo 3 tentativas e bloqueio após 2 sem progresso. São limites conservadores ajustáveis dentro do contrato; o preparador só valida coerência, o runner deve impô-los. Retomada não renova deadline nem repõe orçamento. Falha repetida exige nova hipótese ou bloqueio, não loop infinito.

Reutilizar supervisor MIKE/runner vigente quando observado. Não iniciar segundo scheduler, copiar LaunchAgent para Windows ou criar executor paralelo. Autorização já concedida continua válida no seu escopo; não repetir aprovações por rotina. Credenciais, pagamento ou decisão material ainda ausente pedem intervenção específica. A infraestrutura de aplicações e a VPS exigem adoção no próprio ambiente; alterar a central não comprova essa adoção.

## Checkpoint e aceitação

Usar [HARNESS_CHECKPOINT.md](../templates/HARNESS_CHECKPOINT.md) como mapa dos campos, preservando o formato equivalente do projeto. Persistir atomicamente em entregas verificadas, antes de efeitos externos e em trocas de executor; o runner aplica o intervalo máximo definido. Registrar a próxima ação concreta e os controles ainda pendentes.

Aceite desta preparação: fontes suficientes e rastreáveis, pacote íntegro dentro do limite, próximos nós e registros definidos, lacunas de runtime explícitas e verificações proporcionais. Qualidade da execução depende também do aceite do produto e de testes/revisão no projeto; esta política não garante acerto absoluto ou 24 horas observadas.

[Contrato comum](CONTRATO_COMUM.md) · [Contexto](CONTEXTO_E_MEMORIA.md) · [Economia](ECONOMIA_ASTRA.md) · [P17](../p/P17.md) · [P18](../p/P18.md) · [P30](../p/P30.md)
