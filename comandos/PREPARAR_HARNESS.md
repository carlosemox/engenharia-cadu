# Preparar contexto e harness de 24 horas

3.2.0 · 01/12/2026 · [English](PREPARAR_HARNESS.en.md) · [Español](PREPARAR_HARNESS.es.md)

Cole na conversa do agente no projeto identificado. O comando prepara o projeto; a ativação exige controles reais do runner.

## Comando completo
```text
CADU — PREPARAR CONTEXTO E HARNESS 24H
Recupere a intenção, o objetivo e a autorização já concedidos para o projeto aberto. Fixe a revisão da Engenharia Cadu. Leia politicas/CONTRATO_COMUM.md e politicas/CONTEXTO_HARNESS_24H.md uma vez nessa revisão.

1. Confira raiz, remoto, HEAD, alterações locais e host observado. Aproveite Windows, WSL ou VPS já informados; confirme somente o que falta. Inventarie a fila, o supervisor e os registros existentes antes de propor arquivos novos.
2. Mapeie índice, briefing/PRD, TRD/contratos, decisões, tarefa/aceite, autorização, estado e evidências. Preserve equivalentes. Concilie conflito material; registre desconhecidos. Não carregue todo o acervo nem crie segunda fila.
3. Selecione uma tarefa elegível e seu próximo resultado verificável. Construa um manifesto de fontes pertinentes com papéis, hashes e trechos; mantenha detalhes sob demanda. Use templates/HARNESS_CONTEXT.example.json como referência inativa, adaptada ao projeto e ao SHA real. O alvo inicial de 24.000 bytes é ajustável e não mede tokens faturados.
4. Quando o script revisado estiver disponível e a preparação autorizada, use scripts/prepare_harness.py --check, depois --out em pasta privada nova fora do projeto; --verify antes de entregar o pacote. Não sobrescreva fontes ou publique dados privados. Sem script disponível, registre a tarefa de adoção; não alegue pacote validado.
5. Aplique a contribuição da fase em orquestracao/harness-stages.json. Deixe delta, evidências, limites restantes e próxima ação nos registros canônicos. A documentação acompanha cada comando, sem repetir histórico. Preserve deadline e tentativas ao retomar.
6. Localize evidências atuais de host, adapter/autenticação, isolamento, fila/lease/fencing, parada, recuperação, orçamento imposto, revisão, efeitos externos e backup. O preparador só confirma referências e integridade; não homologa os recibos nem ativa o runner.
7. Reutilize o controlador vigente. Para ativação autorizada, siga P17 e seus ensaios reais. Uma missão pode durar até o limite aprovado de 24 horas, terminando antes se o escopo acabar. Aguarde eventos ou use backoff determinístico quando não houver tarefa; não invoque IA para polling nem invente backlog.
8. Entregue mapa de fontes, pacote/validação, contribuições já preparadas, lacunas concretas do runner e próximo nó autorizado. Métricas ausentes ficam null/NOT_OBSERVED. Não prometa perfeição, economia percentual ou execução 24h sem medição/evidência.
```

[Política completa](../politicas/CONTEXTO_HARNESS_24H.md) · [Script](../scripts/prepare_harness.py) · [Checkpoint](../templates/HARNESS_CHECKPOINT.md)
