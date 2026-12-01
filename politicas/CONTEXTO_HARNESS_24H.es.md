# Contexto por tarea y preparación continua del harness

Versión 3.2.0 · 01/12/2026 · [Português](CONTEXTO_HARNESS_24H.md) · [English](CONTEXTO_HARNESS_24H.en.md)

Aplicar a todos los comandos. Reducir redescubrimiento, repeticiones y errores por entrega aceptada. Cada etapa prepara el proyecto para la siguiente ejecución. Una duración autorizada de 24 horas es un límite, no una obligación de ocupar tiempo ni garantía de perfección. Preparar contexto no inicia ni demuestra un servicio persistente.

## Flujo único

`RECUPERAR → SELECCIONAR → CONTRATAR → EJECUTAR → VERIFICAR → REGISTRAR DELTA → PRÓXIMO NODO`

1. Recuperar intención, autorización vigente, índice, estado y cola existentes. Confirmar host observado: Windows nativo, WSL, contenedor o remoto. Reutilizar decisiones válidas; preguntar solo lo que falta y cambia la acción. Una nueva sesión no exige redescubrir todo el proyecto.
2. Elegir una tarea elegible por dependencias y aceptación. Fijar SHA del método, fuentes relevantes, recursos modificables y límites. La solicitud aislada sigue aislada. Análisis, entrevistas e investigación preparan el harness sin iniciar ejecución de código.
3. Entregar un paquete breve: objetivo, requisito, aceptación, autorización, estado, decisiones pertinentes y referencias. Bibliotecas, logs completos e historial siguen recuperables fuera del contexto inicial.
4. Ejecutar, observar y verificar el menor incremento útil. Corregir causas respaldadas por evidencia; identificar hipótesis inciertas. El resultado del modelo no equivale a aceptación. Revisar proporcionalmente al riesgo.
5. Registrar solo delta, evidencia, consumo observado y próxima tarea en la cola canónica. Actualizar los documentos afectados. Continuar trabajo elegible autorizado sin otro comando pegado; los bloqueos detienen dependientes. El fin del alcance termina la misión.

## Documentación con una fuente responsable

| Papel | Contenido y recuperación |
| --- | --- |
| Índice breve / AGENTS | Ubicación de perfil, requisitos, arquitectura, tareas, decisiones y evidencias; comandos de trabajo. |
| Producto | Briefing, PRD, recorridos y criterios con IDs; recuperar los requisitos de la tarea. |
| Arquitectura | TRD, contratos, límites y ADRs pertinentes; revisar consumidores y efectos compartidos. |
| Estado | Resultado actual, HEAD, cambios locales, bloqueos y próxima acción; sin transcripción. |
| Tarea y autorización | Objetivo verificable, archivos/recursos, dependencias, operaciones permitidas, responsable, límites y revisión. |
| Checkpoint | Delta, evidencia, recursos, efectos externos inciertos y límites restantes. |
| Evidencia / aprendizaje | Logs completos privados; resumen con comando, resultado, versión y referencia. Las lecciones candidatas requieren evidencia, alcance e invalidación. |

Mapear documentos equivalentes existentes. Una fuente puede cumplir varios papeles; no duplicar PRD, estado, base de datos o cola. [harness-stages.json](../orquestracao/harness-stages.json) especifica lo que deja cada P00–P30; no es otra cola ni exige ejecutar todas las etapas secuencialmente.

## Contexto y economía

- Capa estable: instrucciones y revisión del método, leídas una vez mientras sean válidas en la sesión. Capa del proyecto: índice y decisiones actuales. Capa dinámica: tarea y delta. Detalles: fragmentos/archivos bajo demanda. Cada nuevo worker recibe instrucciones suficientes; no se presupone memoria/cache compartida.
- Buscar nombres, símbolos y referencias antes de abrir archivos completos. Revisar consumidores/contratos según el riesgo. Preferir fuentes canónicas y evidencia actual; conciliar conflictos materiales.
- El preparador comienza con una meta ajustable de **24.000 bytes**. Bytes no son tokens facturados; el límite cubre el paquete generado, no todo el contexto del modelo. Excederlo requiere dividir la tarea, elegir rangos o justificar un límite mayor. Nunca truncar silenciosamente requisitos, errores o aceptación.
- Reutilizar exige hashes, HEAD, estado Git y vigencia de decisiones. El snapshot cubre archivos seleccionados y estado Git, no todo el checkout, base de datos o servicio. Cambiar contenido seleccionado invalida el paquete incluso sin commit.
- Informes breves enlazan logs completos. Scripts realizan búsqueda, parsing, checks y espera sin llamadas LLM para polling. Una cola vacía espera eventos o backoff limitado; no invoca IA solo para anunciar idle.
- Medir input/output/cache/coste según el cliente, incluyendo revisión, fallos, preparación y reanudaciones. Ausente = null/NOT_OBSERVED. P24 compara baseline/candidato con igual aceptación. Menos bytes demuestra un paquete menor, no ahorro monetario.

## Preparador determinístico

`scripts/prepare_harness.py` requiere Python 3.10+ y Git. No ejecuta comandos del proyecto, llama modelos, instala hooks, programa tareas ni crea colas. Revisar el script en la revisión fijada. Adaptar [HARNESS_CONTEXT.example.json](../templates/HARNESS_CONTEXT.example.json) a rutas observadas; el SHA de ejemplo mantiene la plantilla inactiva. Los límites propuestos deben validarse en la misión.

Antes de consultar el estado Git, el preparador rechaza configuraciones efectivas `filter.*.clean` y `filter.*.process`, porque la consulta puede ejecutar filtros. No eliminar la configuración del proyecto para evitar el bloqueo; usar una copia aislada y revisada. El host y el checkout deben mantenerse estables durante la lectura.

```text
python scripts/prepare_harness.py --project "RAIZ_REAL_DEL_PROYECTO" --config "docs/harness-context.json" --check
python scripts/prepare_harness.py --project "RAIZ_REAL_DEL_PROYECTO" --config "docs/harness-context.json" --out "CARPETA_PRIVADA_NUEVA_FUERA_DEL_PROYECTO"
python scripts/prepare_harness.py --project "RAIZ_REAL_DEL_PROYECTO" --config "docs/harness-context.json" --verify "CARPETA_PRIVADA_DEL_PAQUETE"
```

Ejecutar desde el checkout del método. `--check` lee e imprime metadatos; `--out` escribe una carpeta nueva fuera del proyecto; `--verify` compara paquete/fuentes actuales sin escribir. Salidas: `context.md`, `snapshot.json`, `preflight.json`. Nunca sobrescribe archivos existentes. La carpeta padre privada debe existir. Proteger ACLs en Windows; permisos Unix no sustituyen ACLs ni cifrado.

Seleccionar archivos UTF-8 explícitos con `roles`, `delivery: inline|reference` y `lines: [inicio,fin]` opcional. Índice, estado, tarea, autorización y decisiones pertinentes deben estar inline; un archivo puede cumplir varios papeles. Si no hay decisión previa, registrarlo. Las referencias conservan hashes del archivo completo. Se rechazan rutas absolutas, travesía, symlinks, archivos típicos de credenciales y patrones conocidos de secretos. El filtro es parcial: el coordinador revisa el paquete y conserva los datos privados en su proyecto. Nunca publicar paquetes de clientes en esta central.

Errores o cambios durante la lectura bloquean generación. Un hash no es firma ni lock: usar snapshot aislado o ventana sin escritores al generar, verificar y entregar; el runner aplica exclusión real. Regenerar en carpeta nueva tras cambios autorizados. El consumidor recibe el paquete validado y el procedimiento de la fase fijado por revisión, no toda la biblioteca.

## Preparación para 24 horas

El informe mantiene `runtime_status=NOT_VERIFIED` y `execution_status=NOT_STARTED`: el preparador no consulta ni activa runners externos. Los recibos son `REFERENCED` o `MISSING`; un archivo presente no demuestra contenido veraz o vigente.

Antes de que P17 active una misión, el controlador verifica evidencias actuales del mismo host, versión, proyecto y perfil:

| Control | Evidencia necesaria |
| --- | --- |
| Host y adapter/auth | Persistencia, cliente autenticado disponible y ejecución/reanudación no interactivas; modalidad ya autorizada, sin secretos en el paquete. |
| Aislamiento | Workspace/permisos delimitados; separar recursos compartidos, datos y producción. |
| Cola/propiedad | Cola única existente, claim atómico, lease/heartbeat y fencing o parada demostrada del escritor anterior. |
| Parada y recuperación | Pausa efectiva antes de nuevos efectos; crash/restart recupera estado y plazo sin duplicar trabajo. |
| Presupuesto | Deadline absoluto y límites efectivos de tareas/intentos/consumo. API pagada exige techo financiero aplicable; duración no limita coste. |
| Revisión | Aceptación y evidencia del candidato; revisor según riesgo; el ejecutor no redefine aprobación. |
| Efectos externos | Registro de intención, ID/idempotencia y conciliación de resultados inciertos antes de retry. |
| Backup | Cobertura y restauración pertinentes; checkpoint no es backup de base de datos/secretos. |

Valores propuestos iniciales: un escritor, misión hasta 86.400 segundos, tarea hasta 1.800 segundos, checkpoint hasta 300 segundos, máximo tres intentos y bloqueo tras dos sin progreso. Son límites conservadores ajustables en el contrato; el preparador valida coherencia y el runner los aplica. Reanudar no extiende deadlines ni repone presupuesto. Fallos repetidos exigen nueva hipótesis o bloqueo, no bucle infinito.

Reutilizar supervisor MIKE/runner vigente observado. No iniciar segundo scheduler, copiar LaunchAgent a Windows ni crear ejecutor paralelo. La autorización concedida continúa vigente en su alcance; no repetir aprobaciones rituales. Credenciales, pagos o decisiones materiales ausentes requieren intervención específica. Aplicaciones y VPS necesitan adopción en su propio entorno; cambiar la central no demuestra ese despliegue.

## Checkpoint y aceptación

Usar [HARNESS_CHECKPOINT.md](../templates/HARNESS_CHECKPOINT.md) como mapa de campos conservando un equivalente del proyecto: identidad/revisión, objetivo/aceptación, delta, hash/fuentes del paquete, evidencia, responsables/recursos, efectos externos, plazo original/presupuesto restante, próxima acción, parada y consumo observado. Persistir atómicamente en entregas verificadas, antes de efectos externos y al cambiar ejecutor. El runner aplica el intervalo máximo. Conservar el checkpoint válido anterior hasta completar su sustitución.

Aceptación de preparación: fuentes suficientes y trazables, paquete íntegro dentro del límite, próximos nodos/registros definidos, lagunas de runtime explícitas y verificaciones proporcionales. La calidad también depende de aceptación del producto y pruebas/revisión del proyecto. Esta política no garantiza acierto absoluto ni 24 horas observadas.

[Contrato común](CONTRATO_COMUM.md) · [Contexto](CONTEXTO_E_MEMORIA.md) · [Economía](ECONOMIA_ASTRA.md) · [P17](../p/P17.md) · [P18](../p/P18.md) · [P30](../i18n/P30.es.md)
