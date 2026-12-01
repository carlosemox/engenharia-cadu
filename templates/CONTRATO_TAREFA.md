# Contrato de tarefa — TEMPLATE INATIVO

## Identidade
ID; resultado verificável; requisito; fase/prompt; responsável; revisor; versão/snapshot de entrada; fonte da autorização.

## Contexto necessário
Caminhos e trechos de PRD/fluxo/TRD/design/integrações; decisões; pressupostos reversíveis explícitos; lacunas materiais. Não colar conversa inteira.

## Escopo
Arquivos permitidos e excluídos; operações; recursos mutáveis; isolamento; dependências; limites de dados. Se o conjunto de arquivos/recursos for incerto, investigar antes de paralelizar.

## Execução
Cliente/versão/modelo pretendido e observado; autenticação por modalidade, nunca valor; ferramentas/skills versionadas; budget de duração/tentativas/concorrência/consumo aprovado; checkpoints. Valor ausente não libera execução prolongada.

## Aceite
Comportamento positivo/negativo; invariantes; verificações e comandos inspecionados; critérios visuais; integração real versus mock; limites da evidência; revisão necessária.

## Efeitos e recuperação
Ação externa; destino; alçada; ID/idempotência; procedimento para resultado incerto; rollback/forward fix; recursos próprios que podem ser encerrados.

## Retorno
Estado; artefatos/diff; versão/ambiente; checks realmente executados; achados; pendências; consumo observado; próxima ação. Conclusão do implementador não substitui revisão.

## Recuperação e economia V2.3

Fontes e condições de invalidação; índice derivado e fallback; limite de tentativas; critério observável de progresso; contribuição de cada agente; origem/semântica dos contadores. Preservar status de saída e acesso aos logs completos. Aprendizados candidatos exigem evidência e escopo antes de reutilização.


## Continuidade econômica — V3.2

Referenciar pacote da tarefa, hash/revisão e invalidação; contribuição da fase em `orquestracao/harness-stages.json`; prazo absoluto e consumo restante; checkpoint incremental e próxima ação elegível. Reutilizar a fila e documentos existentes. [Campos de checkpoint](HARNESS_CHECKPOINT.md) e [configuração inativa](HARNESS_CONTEXT.example.json).
