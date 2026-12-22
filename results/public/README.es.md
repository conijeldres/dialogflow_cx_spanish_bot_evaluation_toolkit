# Evidencias públicas de evaluación

[English version](README.md) | [Inicio del proyecto](../../README.es.md) | [Índice de experimentos](../../docs/experiments/README.es.md)

La exportación local de datos públicos del 17 de diciembre de 2026 utilizó el [script exportador](../../scripts/export_public_nlu_results.py) y el [inventario histórico de evidencias](../../docs/experiments/evidence_inventory_2026-12-17.csv). Verificó las huellas SHA-256 de origen, los recuentos de casos y los aciertos de intent. El exportador no realizó solicitudes a la API de Dialogflow.

## Archivos

| Archivo | Contenido | Filas de datos |
|---|---|---:|
| [nlu_predictions.csv](nlu_predictions.csv) | Predicciones por caso de los 65 CSV fuente incluidos | 3.380 |
| [nlu_run_summary.csv](nlu_run_summary.csv) | Nombres de archivos fuente, huellas SHA-256, recuentos y métricas | 65 |
| [cross_version_case_comparison.csv](cross_version_case_comparison.csv) | Número de versiones correctas por caso en tres cohortes de cuatro versiones | 52 |
| [duplicate_group_members.csv](duplicate_group_members.csv) | ID, tipo y miembros de cada grupo de duplicados | 15 |
| [duplicate_probes.csv](duplicate_probes.csv) | Metadatos y predicciones de las pruebas controladas | 52 |

Se verificaron los 70 CSV fuente; se excluyeron cuatro ejecuciones V2/V3 mal etiquetadas y un artefacto local mutable. Las 3.380 filas de predicciones corresponden a 65 × 52 registros archivo-caso, no a observaciones independientes. Las comparaciones de cohortes utilizan una ejecución por versión tras comprobar la concordancia de predicciones entre repeticiones.

## Diccionario de campos

| Campo | Significado |
|---|---|
| `source_file`, `source_sha256` | Identificador del CSV histórico local y huella registrada; la huella corresponde al original, no a su proyección pública. |
| `version_id` | Número local de versión del flujo, no identificador completo del recurso cloud. Un campo vacío no acredita una versión verificada. |
| `test_id` | Identificador estable del caso; consultar el [plan contextualizado](../../data/evaluation/nlu_test_plan_contextualized.csv) para su definición. Las primeras evaluaciones pueden utilizar otro protocolo. |
| `evaluation_mode` | Modalidad single-turn o multiturn, cuando está registrada. |
| `expected_intent`, `predicted_intent`, `intent_correct` | Intent esperado, intent seleccionado e indicador de coincidencia, incluido NO_MATCH. |
| `confidence`, `match_type` | Confianza reportada y tipo de coincidencia; la confianza no garantiza corrección. |
| `cases`, `correct`, `accuracy_pct`, `evaluation_modes` | Denominador, aciertos, porcentaje y distribución registrada por modalidad. |
| `baseline_correct`, `contact_person_correct`, `attention_schedule_correct` | Número de versiones correctas por caso (0–4); los campos delta comparan las candidatas con la referencia. |
| `group_id`, `duplicate_type`, `intent` | Grupo de duplicados, tipo exacto o normalizado e intent miembro. |
| `probe_id`, `context`, `setup_valid`, `current_page`, `status` | Identificador de prueba, contexto, validez de preparación, página activa y estado registrado. |

## Alcance y reproducibilidad

Las expresiones completas de los logs históricos, rutas de sesión y recursos, snapshots brutos del agente, valores de parámetros y credenciales quedan fuera de esta exportación pública. Los CSV originales permanecen en local. La exportación no demuestra por sí sola la ausencia de información personal en nombres de intents o páginas definidos por el usuario; futuras publicaciones requieren revisión de privacidad.

Los CSV públicos permiten analizar el benchmark de desarrollo documentado, no rendimiento en un holdout independiente ni éxito conversacional de extremo a extremo. Reproducir predicciones en vivo requiere un agente equivalente autorizado y la configuración/versión correspondiente; la exportación no constituye el agente entrenado. Volver a ejecutar el exportador requiere los CSV originales en local y genera el README de evidencias en inglés; esta guía española se mantiene como documentación complementaria.

Véanse [metodología](../../docs/evaluation_methodology.es.md), [métricas](../../docs/evaluation_metrics_es.md) y [glosario técnico](../../docs/glossary.es.md).
