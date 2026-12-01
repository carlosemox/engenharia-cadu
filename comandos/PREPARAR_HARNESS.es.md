# Preparar contexto y harness de 24 horas

3.2.0 · 01/12/2026 · [Português](PREPARAR_HARNESS.md) · [English](PREPARAR_HARNESS.en.md)

Pegar en la conversación del agente del proyecto identificado. La preparación necesita controles reales del runner antes de activarlo.

## Comando completo
```text
CADU — PREPARAR CONTEXTO Y HARNESS DE 24 HORAS
Recupere intención, objetivo y autorización vigente del proyecto abierto. Fije la revisión de Engenharia Cadu. Lea politicas/CONTRATO_COMUM.md y politicas/CONTEXTO_HARNESS_24H.es.md una vez en esa revisión.

1. Compruebe raíz, remoto, HEAD, cambios locales y host observado. Reutilice Windows, WSL o VPS conocidos; confirme solo lagunas. Inventaríe cola, supervisor y registros existentes antes de proponer archivos nuevos.
2. Mapee índice, briefing/PRD, TRD/contratos, decisiones, tarea/aceptación, autorización, estado y evidencias. Preserve equivalentes. Concilie conflictos materiales; registre desconocidos. No cargue todo el archivo ni cree otra cola.
3. Elija una tarea elegible y su próximo resultado verificable. Construya un manifiesto de fuentes pertinentes con papeles, hashes y rangos; mantenga detalles bajo demanda. Adapte templates/HARNESS_CONTEXT.example.json, inactivo, al proyecto y SHA real. La meta inicial de 24.000 bytes es ajustable y no mide tokens facturados.
4. Cuando el script revisado esté disponible y la preparación autorizada, use scripts/prepare_harness.py --check, luego --out en carpeta privada nueva fuera del proyecto; --verify antes de entregar. No sobrescriba fuentes ni publique datos privados. Sin script, registre la tarea de adopción; no declare paquete validado.
5. Aplique la contribución de la fase en orquestracao/harness-stages.json. Deje delta, evidencias, límites restantes y próxima acción en registros canónicos. La documentación acompaña cada comando sin repetir historial. Conserve plazos e intentos al reanudar.
6. Localice evidencias actuales de host, adapter/autenticación, aislamiento, cola/lease/fencing, parada, recuperación, presupuesto impuesto, revisión, efectos externos y backup. El preparador confirma solo referencias e integridad; no homologa recibos ni activa el runner.
7. Reutilice el controlador vigente. La activación autorizada sigue P17 y ensayos reales. La misión puede durar hasta el límite aprobado de 24 horas y termina antes al completar el alcance. Espere eventos o backoff determinístico sin tareas elegibles; no invoque IA para polling ni invente backlog.
8. Entregue mapa de fuentes, paquete/validación, contribuciones preparadas, lagunas concretas del runner y próximo nodo autorizado. Métricas ausentes = null/NOT_OBSERVED. No prometa perfección, ahorro porcentual o ejecución 24h sin medición/evidencia.
```

[Política completa](../politicas/CONTEXTO_HARNESS_24H.es.md) · [Script](../scripts/prepare_harness.py) · [Campos de checkpoint](../templates/HARNESS_CHECKPOINT.md)
