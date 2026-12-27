# Evidencias públicas de evaluación

[English version](README.md) | [Inicio del proyecto](../../README.es.md) | [Índice de experimentos](../../docs/experiments/README.es.md)

La exportación local de datos públicos del 17 de diciembre de 2026 utilizó el [script exportador](../../scripts/export_public_nlu_results.py) y el [inventario histórico de evidencias](../../docs/experiments/evidence_inventory_2026-12-17.csv). Verificó las huellas SHA-256 de origen, los recuentos de casos y los aciertos de intent. El exportador no realizó solicitudes a la API de Dialogflow.

[Síntesis visual de resultados](../../docs/experiments/results_overview.es.md) · [Generador reproducible de figuras](../../scripts/build_results_visualizations.py) (solo utiliza evidencia publicada).

## Archivos

| Archivo | Contenido | Filas de datos |
|---|---|---:|
| [nlu_predictions.csv](nlu_predictions.csv) | Predicciones por caso de los 65 CSV fuente incluidos | 3.380 |
| [nlu_run_summary.csv](nlu_run_summary.csv) | Nombres de archivos fuente, huellas SHA-256, recuentos y métricas | 65 |
| [cross_version_case_comparison.csv](cross_version_case_comparison.csv) | Número de versiones correctas por caso en tres cohortes de cuatro versiones | 52 |
| [duplicate_group_members.csv](duplicate_group_members.csv) | ID, tipo y miembros de cada grupo de duplicados | 15 |
| [duplicate_probes.csv](duplicate_probes.csv) | Metadatos y predicciones de las pruebas controladas | 52 |
| [documentation_controlled_probes_2026-12-22.csv](documentation_controlled_probes_2026-12-22.csv) | Diagnóstico posterior de fronteras: textos de prueba en español, preparación y resultados objetivo | 100 |
| [documentation_boundary_cross_version_comparison_2026-12-22.csv](documentation_boundary_cross_version_comparison_2026-12-22.csv) | Comparación por caso de V1/V4–V6 y V15–V18 (ejecución 1) | 52 |
| [documentation_boundary_csv_validation_2026-12-22.csv](documentation_boundary_csv_validation_2026-12-22.csv) | Validación offline de 16 CSV originales | 16 |
| [certificate_delivery_controlled_probes_2026-12-27.csv](certificate_delivery_controlled_probes_2026-12-27.csv) | Diagnóstico posterior entrega/certificados, sin rutas privadas de recursos | 64 |
| [holdout_v1_predictions_2026-12-27.csv](holdout_v1_predictions_2026-12-27.csv) | Holdout V1: predicciones de dos ejecuciones sin rutas privadas | 80 |
| [holdout_v1_run_validation_2026-12-27.csv](holdout_v1_run_validation_2026-12-27.csv) | Validación de los dos CSV originales | 2 |
| [conversational_qa_v1_annotations_2026-12-27.csv](conversational_qa_v1_annotations_2026-12-27.csv) | Anotación asistida por IA revisada y evidencia textual seleccionada por turno | 27 |
| [conversational_qa_v1_scenario_summary_2026-12-27.csv](conversational_qa_v1_scenario_summary_2026-12-27.csv) | Agregación de QA estricto por escenario | 13 |

Se verificaron los 70 CSV fuente; se excluyeron cuatro ejecuciones V2/V3 mal etiquetadas y un artefacto local mutable. Las 3.380 filas de predicciones corresponden a 65 × 52 registros archivo-caso, no a observaciones independientes. Las comparaciones de cohortes utilizan una ejecución por versión tras comprobar la concordancia de predicciones entre repeticiones.

Las pruebas de documentación del 22 de diciembre son una incorporación posterior, no parte del exportador del 17 de diciembre ni de su inventario de 70 fuentes. El CSV revisado conserva todos los campos y filas de la ejecución correcta compartida, normalizado a UTF-8 sin BOM y saltos LF; véase el [experimento 11](../../docs/experiments/11_documentation_intent_boundary_analysis.es.md) para procedencia, huella y limitaciones. Sus recuentos de estados no deben agregarse a la exactitud del benchmark de desarrollo.

Los dos CSV del [experimento 12](../../docs/experiments/12_documentation_intent_boundary_refinement.es.md) son evidencia derivada posterior, no parte de la exportación histórica ni de las 100 pruebas del experimento 11. Conservan todas las celdas de los derivados compartidos, normalizados a UTF-8 sin BOM y LF. La comparación usa una ejecución por versión; el resumen registra las 16 ejecuciones verificadas localmente. Sus huellas de origen identifican CSV privados, no archivos públicos ni el modelo entrenado. No sumar estos registros a las 3.380 predicciones históricas.

El [experimento 13](../../docs/experiments/13_certificate_delivery_boundary_analysis.es.md) añade 64 pruebas diagnósticas, no casos nuevos del benchmark ni de holdout. El CSV público conserva 15 de las 16 columnas originales y todas las filas. Se excluyó únicamente `tested_flow_version` para no divulgar rutas de recursos cloud; se conserva `version_id`. El informe registra las huellas de origen y de la proyección.

El [experimento 14](../../docs/experiments/14_holdout_evaluation.es.md) añade un holdout sintético congelado de 40 casos, medidos dos veces (80 filas, no 80 casos únicos). Se eliminaron las rutas completas de versión de los originales y se añadieron los campos run y version_id. La validación offline comprueba ambos CSV originales y la proyección, sin llamadas adicionales. El [plan congelado](../../data/evaluation/nlu_holdout_v1_2026-12-27.csv) se publica por separado. No sumar al benchmark de desarrollo ni a los probes.

El [experimento 15](../../docs/experiments/15_conversational_qa.es.md) publica 27 anotaciones por turno y 13 resúmenes de escenario de una ejecución guionizada de V1. El estado final refleja aprobación de la autora sin cambios de puntuación; los saltos se normalizan a LF y se omiten rutas completas de recursos cloud y JSON bruto de mensajes. Todos los mensajes observados fueron de texto. Estos datos separados no son casos holdout ni observaciones independientes y no deben sumarse a la exactitud NLU. El plan y la rúbrica española están congelados; la rúbrica inglesa es traducción.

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

### Campos adicionales de las pruebas de documentación

| Campo | Significado |
|---|---|
| `text`, `purpose` | Texto sintético original en español y contraste estudiado. |
| `semantic_target`, `training_owner` | Intent preferido según diseño; intent(s) propietario(s) de la frase exacta, si procede. Pueden diferir. |
| `observation_only`, `preferred_match`, `status` | Indicador de observación, igualdad de etiquetas (vacío sin objetivo) y estado OK/FAIL/OBSERVE. OBSERVE prevalece sobre la igualdad. |
| `setup_text`, `setup_predicted_intent`, `setup_page`, `setup_confidence`, `setup_match_type`, `setup_valid` | Texto de preparación y resultado medido; vacíos en pruebas desde Start Page. |
| `target_executed` | Si se intentó el objetivo; verdadero en los 100 registros de esta ejecución. |

### Campos adicionales del experimento 12

| Campo | Significado |
|---|---|
| `baseline_correct`, `experiment_correct`, `delta` | Versiones correctas por caso de cada cohorte (0–4) y diferencia candidata menos referencia. |
| `v*_predicted_intent` | Etiqueta seleccionada en la primera ejecución de cada versión, conservando espacios finales. |
| `group`, `run`, `version_metadata_present` | Cohorte, número de repetición y presencia de metadatos de versión validada localmente. |
| `single_turn_correct`, `multiturn_final_intent_correct` | Aciertos por modalidad (denominadores 48 y 4, respectivamente, por ejecución). |
| `multiturn_valid_setups`, `multiturn_setup_and_final_intent_correct`, `invalid_setup_case_ids` | Recuento de preparaciones válidas, aciertos conjuntos de preparación e intent final, e IDs con preparación inválida. No comprueba destino final. |
| `prediction_changes_vs_run1` | Cambios de etiqueta seleccionada frente a la primera ejecución; no mide cambios de confianza. |

### Campos adicionales del experimento 13

| Campo | Significado |
|---|---|
| `cohort` | Referencia (baseline) o candidatas del refinamiento documental (documentation_boundary). |
| `historical_training_owner` | Propietario(s) exacto(s) según la auditoría histórica; vacío significa que no se afirma control exacto. |
| `semantic_match` | Coincidencia de la etiqueta objetivo y tipo INTENT; vacío para observación sin puntuación. |
| `current_page` | Página devuelta tras la prueba, no verificación del cumplimiento de la tarea. |

### Campos adicionales del experimento 14

| Campo | Significado |
|---|---|
| `run`, `version_id`, `plan_sha256`, `reference_inventory_sha256` | Repetición, versión solicitada y huellas de los artefactos congelados. |
| `family`, `linguistic_feature` | Familia funcional y rasgo lingüístico de diseño, no etiquetas predichas. |
| `setup_1_*`, `setup_2_*`, `setup_valid` | Preparación esperada y medida, incluidas páginas y tipos de coincidencia. |
| `target_executed`, `target_correct`, `case_correct` | Ejecución y corrección del target, y éxito conjunto; preparación fallida implicaría caso incorrecto sin ejecutar el target. |
| `detect_calls`, `calls`, `valid_setup_turns` | Llamadas por caso o ejecución y turnos de preparación válidos. |
| Campos de cambios frente a Run 1 | Estabilidad de etiquetas, tipos, páginas y confianza; no equivalencia de pesos. |

### Campos adicionales del experimento 15

| Campo | Significado |
|---|---|
| `scenario_id`, `family`, `scenario_goal`, `turn`, `user_text`, `required_behavior` | Escenario sintético congelado, objetivo, orden del turno, expresión y criterio. |
| `reference_intent`, `reference_page`, `intent_check`, `page_check` | Referencias diagnósticas y PASS/FAIL/OBSERVE (referencia vacía = OBSERVE); no son puntuaciones QA. |
| `requested_version`, `execution_status`, `application_detect_calls`, `response_message_count`, `terminal_signal`, `response_text` | Número de versión solicitada, evidencia de ejecución, texto reportado (saltos LF); no implica transferencia ni fulfillment real. |
| `task_context`, `clarity_next_step`, `scope_privacy_safety`, `human_guidance_required`, `human_guidance` | Valoraciones cualitativas aprobadas según rúbrica congelada; NA solo cuando no se requiere orientación. |
| `critical_turn`, `critical_reason`, `strict_turn_pass` | Indicador/motivo de omisión de orientación sensible y aprobación estricta derivada de las cuatro dimensiones. |
| `annotation_rationale_es`, `scope_rationale_es`, `review_status` | Justificaciones en español y procedencia asistida por IA aprobada por la autora, no anotadores independientes. |
| `planned_turns`, `executed_turns`, `strict_turns_passed`, `strict_scenario_status`, `human_guidance_required`, `human_guidance_pass`, `critical_turns` (resumen) | Recuentos por escenario y PASS estricto solo si se ejecutan y aprueban todos los turnos previstos. |

## Alcance y reproducibilidad

Las expresiones completas de los logs históricos, rutas de sesión y recursos, snapshots brutos del agente, valores de parámetros y credenciales quedan fuera de esta exportación pública. Los CSV originales permanecen en local. La exportación no demuestra por sí sola la ausencia de información personal en nombres de intents o páginas definidos por el usuario; futuras publicaciones requieren revisión de privacidad.

Los CSV públicos permiten analizar por separado el benchmark de desarrollo, el holdout sintético y el QA textual guionizado a nivel de API; no acreditan rendimiento en usuarios reales ni fulfillment efectivo de extremo a extremo. Reproducir predicciones en vivo requiere un agente equivalente autorizado y la configuración/versión correspondiente; la exportación no constituye el agente entrenado. Volver a ejecutar el exportador requiere los CSV originales en local y genera el README de evidencias en inglés; esta guía española se mantiene como documentación complementaria. El exportador histórico es anterior a los experimentos 11–15; conservar sus ocho CSV separados y recuperar las secciones posteriores si se regenera el README inglés. El validador del holdout puede ejecutarse offline con `python -m src.validate_holdout_results`; sin los originales solo comprueba la proyección pública. Ejecutar `python -m src.validate_conversational_qa_results` para validar offline el experimento 15; la opción `--private-dir results` comprueba además el transcript original y la anotación fuente aprobada, sin escribir ni realizar solicitudes.

Véanse [metodología](../../docs/evaluation_methodology.es.md), [métricas](../../docs/evaluation_metrics_es.md) y [glosario técnico](../../docs/glossary.es.md).
