# Registro experimental y estado de evidencia

[Versión en inglés](experiment_log.md) | [Inicio del proyecto](../../README.es.md) | [Índice de experimentos](README.es.md)

Registro retrospectivo, 17-12-2026. Las métricas proceden del inventario local; las observaciones por caso, de los logs de ejecución y auditoría compartidos previamente, salvo indicación contraria. Véase el [inventario de evidencia](evidence_inventory_2026-12-17.csv). Los CSV originales y el estado del agente no se han inspeccionado de forma independiente durante esta sesión de documentación.

## Alcance y reglas de medición

Registro retrospectivo que separa cambios exploratorios de borrador, cambios de protocolo, versiones candidatas y controles de solo lectura. Cada fila del inventario corresponde a un CSV con 52 casos: 70 archivos = 3.640 filas archivo-caso, no observaciones únicas. El inventario local recalcula exactitud final comparando expected_agent_intent y predicted_intent. Los 70 conteos registrados y recalculados coinciden. Se marcan cuatro afirmaciones de versión inválidas y un artefacto local mutable. Los otros 65 no están automáticamente validados de forma independiente. El inventario es un registro indirecto de CSV locales; los originales permanecen en el entorno del repositorio. Se registraron huellas SHA-256, pero aquí no se recalcularon desde los CSV brutos. Dos archivos comparten huella; no demuestra independencia experimental.

## Cronología exploratoria

| Fecha | Estado / intervención | Exactitud | Prefijo del CSV |
|---|---|---:|---|
| 2026-11-06 | Benchmark inicial | 25/52 (48.08%) | `nlu_evaluation_results_baseline_…` |
| 2026-11-09 | Adición de saludo | 26/52 (50.00%) | `nlu_evaluation_results_after_welcome_fix_…` |
| 2026-11-10 | Candidato contacto equipo de apoyo | 28/52 (53.85%) | `nlu_evaluation_results_contact_support_…` |
| 2026-11-12 | Variantes horarios + derivación | 27/52 (51.92%) | `nlu_evaluation_results_after_tu031_tu034_…` |
| 2026-11-12 | Restauración del checkpoint histórico 53,85% | 27/52 (51.92%) | `nlu_evaluation_results_restored_53_85_…` |
| 2026-11-12 | Adiciones servicios de apoyo | 27/52 (51.92%) | `nlu_evaluation_results_after_support_services_…` |
| 2026-11-12 | Adiciones contacto humano | 31/52 (59.62%) | `nlu_evaluation_results_after_human_contact_run…` |
| 2026-11-13 | Contacto humano ronda 2 | 29/52 (55.77%) | `nlu_evaluation_results_after_human_contact_round2_…` |
| 2026-11-13 | Reversión ronda 2 | 29/52 (55.77%) | `nlu_evaluation_results_after_round2_rollback_…` |
| 2026-11-13 | Variantes de atraso | 27/52 (51.92%) | `nlu_evaluation_results_after_late_variants_…` |
| 2026-11-13 | Reversión de variantes de atraso | 27/52 (51.92%) | `nlu_evaluation_results_after_justify_rollback_…` |
| 2026-11-13 | Versión de flujo 1 (protocolo single-turn) | 31/52 (59.62%) | `nlu_evaluation_results_version_1_…` |

## Borradores contextualizados

| Fecha | Estado / intervención | Exactitud | Prefijo del CSV |
|---|---|---:|---|
| 2026-11-16 | Borrador: otro profesional +3 | 36/52 (69.23%) | `nlu_contextualized_draft_contact_other_…` |
| 2026-11-16 | Control de reentrenamiento del borrador | 36/52 (69.23%) | `nlu_contextualized_draft_retrain_…` |
| 2026-11-16 | Borrador: anotaciones eliminadas | 32/52 (61.54%) | `nlu_contextualized_draft_clean_annotations_…` |
| 2026-11-16 | Borrador restaurado desde V3 | 30/52 (57.69%) | `nlu_contextualized_draft_restored_v3_…` |

## Versiones realmente evaluadas

| Versión | Grupo | Aciertos / 52 | Exactitud | Prefijo del CSV |
|---|---|---:|---:|---|
| V1 | Referencia | 35/52 | 67.31% | `nlu_contextualized_v1_run…` |
| V2 | Otro profesional +3 | 34/52 | 65.38% | `nlu_contextualized_v2_valid_run…` |
| V3 | Otro profesional +3 | 35/52 | 67.31% | `nlu_contextualized_v3_valid_run…` |
| V4 | Referencia | 29/52 | 55.77% | `nlu_baseline_v4_…` |
| V5 | Referencia | 31/52 | 59.62% | `nlu_baseline_v5_…` |
| V6 | Referencia | 33/52 | 63.46% | `nlu_baseline_v6_…` |
| V7 | Contacto humano +3 | 33/52 | 63.46% | `nlu_contact_person_v7_…` |
| V8 | Contacto humano +3 | 31/52 | 59.62% | `nlu_contact_person_v8_…` |
| V9 | Contacto humano +3 | 31/52 | 59.62% | `nlu_contact_person_v9_…` |
| V10 | Contacto humano +3 | 33/52 | 63.46% | `nlu_contact_person_v10_…` |
| V11 | Horario de atención +3 | 32/52 | 61.54% | `nlu_attention_schedule_v11_…` |
| V12 | Horario de atención +3 | 31/52 | 59.62% | `nlu_attention_schedule_v12_…` |
| V13 | Horario de atención +3 | 29/52 | 55.77% | `nlu_attention_schedule_v13_…` |
| V14 | Horario de atención +3 | 32/52 | 61.54% | `nlu_attention_schedule_v14_…` |
| V15 | Refinamiento documental −3 | 35/52 | 67.31% | `nlu_documentation_boundary_v15_…` |
| V16 | Refinamiento documental −3 | 34/52 | 65.38% | `nlu_documentation_boundary_v16_…` |
| V17 | Refinamiento documental −3 | 33/52 | 63.46% | `nlu_documentation_boundary_v17_…` |
| V18 | Refinamiento documental −3 | 34/52 | 65.38% | `nlu_documentation_boundary_v18_…` |

## Diagnósticos de solo lectura

| Fecha | Diagnóstico | Resultado | Decisión |
|---|---|---|---|
| 16-11-2026 | Enrutamiento correcto por versión | Cuatro archivos evaluaron V1 | Invalidar etiquetas V2/V3 incorrectas |
| 16-11-2026 | Análisis por caso entre referencias | 27 siempre correctos / 16 siempre incorrectos / 9 variables | Priorizar errores persistentes y réplicas |
| 30-11-2026 | Probes y auditoría estructural de horarios | TU032 0/4; candidato 124/208 | No promover |
| 17-12-2026 | Control de migración generativa | 4 ejecuciones 35/52; sin cambios de intent en logs | Sin cambio NLU observado |
| 17-12-2026 | Duplicados globales y ámbito | 7 grupos; 9 comparaciones con ámbito común | Distinguir duplicados contextuales y globales |
| 17-12-2026 | Probes duplicados | 13 condiciones, 52 pruebas, sin fallos de preparación | Conservar contextuales; estudiar documentación |
| 22-12-2026 | [Análisis de fronteras entre intents de documentación](11_documentation_intent_boundary_analysis.es.md) | 100 pruebas objetivo; 12/12 preparaciones válidas; tres casos del benchmark 0/4 con y sin el contexto probado | Conservar referencia; proponer refinamiento aislado de fronteras |
| 27-12-2026 | [Diagnóstico entrega/certificados](13_certificate_delivery_boundary_analysis.es.md) | 64 pruebas; TU023 4/4 → 0/4; C05 3/4 → 1/4; C06 4/4 en ambas cohortes | Cerrar optimización exploratoria; conservar V1 y no promover candidatas |

## Intervención replicada posterior (22 de diciembre)

[Experimento 12](12_documentation_intent_boundary_refinement.es.md): tres frases eliminadas de Documentación (25 → 22), con desaparición observada de 34 atributos `auto` y actualización del recuento derivado. V15–V18 comparten la configuración observada aprobada. Validación offline de 16 ejecuciones de referencia/candidatas: 0/416 cambios de intent entre repeticiones, preparaciones 32/32 válidas por cohorte. Comparación de una ejecución por versión: 128/208 → 136/208 (+3,85 puntos porcentuales), TU025 0/4 → 4/4, TU023 4/4 → 0/4. Se preservan 23/27 casos siempre correctos de referencia. No promover; V1 permanece como referencia. El [CSV por caso](../../results/public/documentation_boundary_cross_version_comparison_2026-12-22.csv) y el [resumen de validación](../../results/public/documentation_boundary_csv_validation_2026-12-22.csv) amplían la evidencia pública sin cambiar el inventario del 17 de diciembre.

## Evaluación reservada (27 de diciembre)

[Experimento 14](14_holdout_evaluation.es.md): V1 congelada, 40 casos sintéticos nuevos (35 dentro del dominio y cinco NO_MATCH esperados), dos ejecuciones de 47 llamadas cada una. Ambas: 15/40 (37,50 %); 10/35 dentro del dominio, 5/5 NO_MATCH esperados y 7/7 preparaciones válidas. 22 NO_MATCH inesperados y tres confusiones de intent. 0/40 cambios de etiqueta; una confianza cambia. Se validaron los dos CSV originales offline y se publicaron [80 registros separados](../../results/public/holdout_v1_predictions_2026-12-27.csv) y [dos filas de validación](../../results/public/holdout_v1_run_validation_2026-12-27.csv). No se modifica el holdout ni se reentrena el agente.

## Conversational QA (27 de diciembre)

[Experimento 15](15_conversational_qa.es.md): una ejecución guionizada vía API de V1, 13 escenarios, 27/27 turnos, 27 llamadas, sin omisiones terminales. Controles de intent 25/25 y página 6/6; anotación asistida por IA aprobada por la autora: 8/27 turnos estrictos (29,63 %), 2/13 escenarios estrictos (15,38 %), 2/8 orientaciones humanas requeridas (25,00 %); cinco turnos críticos en cuatro escenarios, por ausencia de orientación en contextos sensibles, no por daño real observado. Se verificaron las dos fuentes privadas y la proyección pública offline. [Turnos revisados](../../results/public/conversational_qa_v1_annotations_2026-12-27.csv) y [resumen de escenarios](../../results/public/conversational_qa_v1_scenario_summary_2026-12-27.csv) separados de las métricas NLU. Conservar V1 y holdout. No se modificó el modelo ni se realizaron llamadas adicionales para documentar.

## Próxima etapa / limitaciones

El [experimento 13](13_certificate_delivery_boundary_analysis.es.md) recomienda finalizar la optimización NLU exploratoria, preservar las candidatas y seleccionar V1 para la evaluación independiente antes de observar resultados de holdout. El [CSV público](../../results/public/certificate_delivery_controlled_probes_2026-12-27.csv) incorpora 64 registros nuevos fuera del inventario histórico; el análisis de publicación no realizó llamadas adicionales a la API. No se afirma rendimiento de producción.



El diagnóstico del 22 de diciembre amplía posteriormente y en modo de solo lectura el registro histórico del 17 de diciembre. Se inspeccionaron su CSV y log de auditoría compartidos; los 100 registros objetivo están disponibles en el [archivo público de evidencia separado](../../results/public/documentation_controlled_probes_2026-12-22.csv), sin sumarse al inventario histórico. No se optimizó el modelo durante este ejercicio de documentación. Excluir archivos invalidados de comparaciones de versión, distinguir referencias y candidatas, conservar experimentos fallidos y mantener intacto el holdout del experimento 14 sin afirmar generalización poblacional. El experimento 15 evalúa calidad textual y páginas reportadas de forma separada de la exactitud NLU. Quedan sin probar fulfillment efectivo, integraciones, interfaz y extracción de entidades/parámetros. Revisar y anonimizar artefactos, IDs de proyectos, credenciales, backups y datos personales antes de publicar. Contrastar CSV y logs originales antes de publicar afirmaciones por caso no validadas aquí de manera independiente.

**Acceso a la evidencia publicada:** [predicciones por caso](../../results/public/nlu_predictions.csv) · [resumen por ejecución](../../results/public/nlu_run_summary.csv) · [guía de evidencias](../../results/public/README.es.md). Las referencias originales a CSV, logs y scripts históricos de los informes identifican artefactos locales; no todos se publican. Verificación del 17 de diciembre: la usuaria comprobó localmente 70/70 huellas; el exportador contrastó los recuentos de casos y aciertos y excluyó los cinco artefactos marcados. No fue una reevaluación del agente.
