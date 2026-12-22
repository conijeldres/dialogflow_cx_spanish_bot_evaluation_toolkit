# Optimización exploratoria de frases de entrenamiento

[Versión en inglés](02_training_phrase_optimization.md) | [Inicio del proyecto](../../README.es.md) | [Índice de experimentos](README.es.md)

Registro retrospectivo, 17-12-2026. Las métricas proceden del inventario local; las observaciones por caso, de los logs de ejecución y auditoría compartidos previamente, salvo indicación contraria. Véase el [inventario de evidencia](evidence_inventory_2026-12-17.csv). Los CSV originales y el estado del agente no se han inspeccionado de forma independiente durante esta sesión de documentación.

## Método

Se ejecutaron simulaciones (dry runs) antes de mutar recursos, actualizar intents seleccionados, entrenar, comprobar casos dirigidos y evaluar globalmente. La API rechazó una actualización inicial por repeat count cero; luego se agregó y verificó la frase. El éxito focalizado no fue suficiente para aceptar cambios.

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

## Historia diagnóstica

- TU020 (contactar al PIE): inicialmente derivación interna 17/20 y NO_MATCH 3/20; tras limpiar sus anotaciones, contacto equipo de apoyo 9/20. Después de limpiar derivación interna, esta última fue seleccionada 20/20. Tres variantes no idénticas de contacto produjeron el intent esperado 20/20 con confianza cercana a 0,873.
- TU031 y TU034: las variantes de horario y derivación lograron 20/20 cada una en pruebas dirigidas, pero la exactitud global conjunta disminuyó de 28/52 a 27/52. Se conservó un checkpoint y se intentó restaurar.
- Servicios de apoyo +5: mejoró TU010; TU011/TU012 siguieron en NO_MATCH y TU013 en horario profesionales. El resultado global permaneció en 27/52.
- Contacto humano +3: TU051 correcto 20/20, resultado global 31/52 (borrador histórico).
- Contacto humano ronda 2: mejoraron TU038 y TU040 en pruebas dirigidas; TU039 siguió en NO_MATCH. El resultado global cayó a 29/52 y la reversión no recuperó el anterior.
- Variantes de atraso: las nuevas frases exactas se reconocieron, pero TU027 siguió en NO_MATCH 20/20. El resultado global disminuyó de 29 a 27 aciertos; la reversión no recuperó el anterior.

## Interpretación

Son estados exploratorios secuenciales, no réplicas independientes de tratamientos controlados. El reentrenamiento y la reversión pueden cambiar predicciones fuera del intent intervenido. La tabla se calcula desde el manifiesto de evidencia; los conteos dirigidos proceden de logs compartidos.

## Scripts y evidencia

`src/add_*_variants.py`, `src/cleanup_contact_support_intent.py`, `src/cleanup_internal_referral_intent.py`, `src/remove_human_contact_variants_round2.py`, `src/remove_justify_late_variants.py`; los prefijos CSV de la tabla corresponden a `results/` local.

**Acceso a la evidencia publicada:** [predicciones por caso](../../results/public/nlu_predictions.csv) · [resumen por ejecución](../../results/public/nlu_run_summary.csv) · [guía de evidencias](../../results/public/README.es.md). Las referencias originales a CSV, logs y scripts históricos de los informes identifican artefactos locales; no todos se publican.
