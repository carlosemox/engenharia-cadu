# Checkpoint incremental — template inativo

Reutilize o registro equivalente do projeto; mantenha um ponteiro atual na fila existente.

| Campo | Conteúdo necessário |
| --- | --- |
| Identidade | Projeto, missão, tarefa, fase, execution ID, revisão do método, HEAD e alterações locais relevantes. |
| Objetivo e aceite | Resultado solicitado, critérios aprovados e fonte da autorização. |
| Delta | Somente o que mudou desde o checkpoint anterior; links para diff e decisões. |
| Contexto | Local privado do pacote, hash, fontes/ranges e motivo de invalidação. |
| Evidência | Comando, versão, resultado PASS/FAIL/NOT_RUN/INCONCLUSIVE, código de saída e log completo recuperável. |
| Recursos | Dono, lease/fencing vigente, processos e artefatos próprios. Nenhum token de lease ou segredo. |
| Efeitos externos | IDs de requisições, idempotência e resultados incertos a reconciliar antes de repetir. |
| Limites | Prazo absoluto original, tempo restante, tentativas usadas, orçamento restante observado. Retomar não zera limites. |
| Próxima ação | Um próximo nó elegível, suas dependências e o que fazer se estiver bloqueado. |
| Parada | Escopo concluído, pausa, falta de progresso, limite ou bloqueio; evidência da parada quando executada. |
| Consumo | Input/output/cache/custo observados; unidade e origem. Ausência = null/NOT_OBSERVED. |

Gravar atomicamente pelo mecanismo do projeto em cada entrega verificada, antes de efeito externo e antes de passar a outro worker. O intervalo de checkpoint é um limite de perda tolerada, imposto pelo runner. O template não programa timers. Preservar o checkpoint anterior até a gravação válida; não repetir transcrições ou copiar documentos canônicos.
