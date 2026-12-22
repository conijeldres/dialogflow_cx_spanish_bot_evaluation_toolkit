# Experimento controlado contacto humano +3

[Versión en inglés](07_contact_person_experiment.md) | [Inicio del proyecto](../../README.es.md) | [Índice de experimentos](README.es.md)

Registro retrospectivo, 17-12-2026. Las métricas proceden del inventario local; las observaciones por caso, de los logs de ejecución y auditoría compartidos previamente, salvo indicación contraria. Véase el [inventario de evidencia](evidence_inventory_2026-12-17.csv). Los CSV originales y el estado del agente no se han inspeccionado de forma independiente durante esta sesión de documentación.

## Hipótesis e intervención (16-11-2026)

Agregar tres variantes a Contacto con una persona (21 a 24 frases):
- Quiero que me comuniquen con una persona real
- Necesito atención directa de alguien del establecimiento
- Prefiero continuar esta conversación con una persona

Se crearon cuatro versiones V7–V10; compare_versions reportó configuración experimental idéntica entre ellas. Comparación con V1/V4/V5/V6 usando una ejecución por versión y el mismo plan de 52 casos. Dos ejecuciones por versión comprobaron repetibilidad.

| Grupo | Observaciones versión-caso correctas | Exactitud |
|---|---:|---:|
| Referencia | 128/208 | 61,54% |
| Contacto humano +3 | 128/208 | 61,54% |

Objetivos: TU038 0/4→0/4; TU039 0/4→0/4; TU040 0/4→2/4. Mejora de aciertos: TU014 +2, TU040 +2, TU050 +2, TU019 +1, TU025 +1, TU041 +1. Regresiones: TU005 −1, TU017 −1, TU023 −2, TU027 −2, TU031 −3. Neto cero.

## Decisión

No promover la candidata. Restaurar los datos de referencia para futuros experimentos y conservar las versiones. Mejorar un objetivo no basta si otros casos regresan y la exactitud global no mejora. La comparación de cuatro versiones es descriptiva, no una afirmación estadística o causal formal.

## Evidencia

`src/add_contact_person_variants.py`, `src/create_contact_person_experiment_replicates.py`; `results/nlu_contact_person_v{7,8,9,10}_run{1,2}_2026-11-16.csv` (patrón de archivos individuales).

**Acceso a la evidencia publicada:** [predicciones por caso](../../results/public/nlu_predictions.csv) · [resumen por ejecución](../../results/public/nlu_run_summary.csv) · [guía de evidencias](../../results/public/README.es.md). Las referencias originales a CSV, logs y scripts históricos de los informes identifican artefactos locales; no todos se publican. Véase también la [comparación por caso y cohorte](../../results/public/cross_version_case_comparison.csv).
