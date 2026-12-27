# Síntesis de resultados — School Support Assistant

[English version](results_overview.md) | [Inicio del proyecto](../../README.es.md) | [Índice experimental](README.es.md) | [Evidencia pública](../../results/public/README.es.md)

**15 experimentos documentados · IA conversacional en español · noviembre–diciembre de 2026**

Esta síntesis utiliza exclusivamente evidencia ya documentada en el portafolio. Presenta por separado la clasificación en el benchmark de desarrollo, el holdout sintético congelado y el QA conversacional guionizado. La elaboración de los gráficos no implicó nuevos experimentos con el agente, entrenamiento, llamadas a la API, despliegues reales ni promoción de candidatas.

## Tres capas de evaluación distintas

| Capa | Referencia | Resultado observado | Qué mide |
|---|---|---|---|
| Benchmark de desarrollo NLU contextualizado | V1, 52 casos reutilizados | 35/52 (67,31 %) | Coincidencia del intent final con el esperado bajo el protocolo corregido |
| Holdout sintético congelado | V1, 40 targets nuevos, dos ejecuciones | 15/40 (37,50 %) en ambas | Éxito conjunto de preparación y target, con uno por intent entrenado y cinco NO_MATCH esperados |
| QA conversacional textual guionizado | V1, 13 escenarios, 27 turnos | 8/27 turnos estrictos (29,63 %); 2/13 escenarios estrictos (15,38 %) | Aprobación de todas las dimensiones aplicables de la rúbrica de respuesta |

El benchmark single-turn inicial fue 25/52 (48,08 %). V1 bajo el protocolo original obtuvo 31/52 (59,62 %); contextualizar cuatro casos de entrevista elevó el resultado observado a 35/52. Es una corrección metodológica, **no** una mejora demostrada de entrenamiento. Las tres filas de la tabla tienen planes y denominadores distintos; no constituyen un ranking, tendencia ni estimación controlada de mejora o generalización.

## 1. Comparaciones replicadas del benchmark de desarrollo

![Cuatro cohortes NLU comparables con recuentos por versión y resultado agregado](figures/01_cohort_comparison.es.png)

| Cohorte | Aciertos / observaciones versión-caso | Diferencia frente a referencia |
|---|---:|---:|
| V1/V4–V6 referencia | 128/208 (61,54 %) | — |
| V7–V10 contacto humano +3 | 128/208 (61,54 %) | 0/208; 0,00 pp |
| V11–V14 horario de atención +3 | 124/208 (59,62 %) | −4/208; −1,92 pp |
| V15–V18 documentación −3 | 136/208 (65,38 %) | +8/208; +3,85 pp |

Cada versión aporta una ejecución sobre los mismos 52 casos. Denominador de cohorte = 4 × 52 = 208 observaciones repetidas versión-caso; puntos porcentuales = (aciertos candidata − aciertos referencia) / 208 × 100, redondeados desde los recuentos sin redondear. Las repeticiones comprueban estabilidad, no aportan observaciones independientes. Versiones creadas por separado con configuración reportada coincidente pueden comportarse de manera distinta. La cuarta cohorte presenta el mayor agregado observado de las cuatro, pero **ninguna candidata fue promovida**. Las modificaciones observadas de configuración incluyen diferencias en metadatos automáticos de anotación del servidor; no se aísla el efecto causal de las frases.

Fuentes: [inventario histórico](evidence_inventory_2026-12-17.csv), [experimento 6](06_cross_version_variability.es.md), [7](07_contact_person_experiment.es.md), [8](08_attention_schedule_experiment.es.md), [12](12_documentation_intent_boundary_refinement.es.md) y [CSV de validación por versión](../../results/public/documentation_boundary_csv_validation_2026-12-22.csv).

## 2. Análisis de regresiones: frontera documental

![Casos siempre correctos, variables e incorrectos, y cambios opuestos de TU023 y TU025](figures/02_documentation_tradeoff.es.png)

En cada caso, el número de versiones correctas (0–4) se clasifica como siempre correcto (4), variable (1–3) o siempre incorrecto (0). La candidata tiene 30 casos siempre correctos frente a 27 en referencia, pero conserva solamente 23/27 casos siempre correctos de la referencia. TU025 mejora de 0/4 a 4/4 y TU023 regresa de 4/4 a 0/4. El diagnóstico posterior reproduce la regresión de TU023 y muestra que sustituir certificado por documento también empeora (3/4 a 1/4). La regresión impidió promover la candidata pese a sumar ocho aciertos netos versión-caso.

Fuentes: [CSV de comparación por caso](../../results/public/documentation_boundary_cross_version_comparison_2026-12-22.csv), [experimento 12](12_documentation_intent_boundary_refinement.es.md), [experimento 13](13_certificate_delivery_boundary_analysis.es.md) y [probes de certificados/entrega](../../results/public/certificate_delivery_controlled_probes_2026-12-27.csv).

## 3. Evaluación reservada

![Recuentos de resultados del holdout para 35 targets dentro del dominio y 5 NO_MATCH esperados](figures/03_holdout_outcomes.es.png)

El plan fue congelado antes de ejecutar y contrastado mediante coincidencia exacta normalizada con el inventario archivado de entrenamiento y textos históricos. Cubre 35 etiquetas entrenadas (un target por etiqueta) y cinco NO_MATCH esperados. De los 35 casos dentro del dominio, 10 se acertaron, 22 produjeron NO_MATCH inesperado y tres seleccionaron otro intent incorrecto. Los cinco NO_MATCH esperados se acertaron. El resultado 15/40 corresponde a ambas ejecuciones; el gráfico usa el run 1, sin contar 80 targets repetidos como casos independientes. El conjunto pequeño, sintético y diseñado deliberadamente no permite estimar exactitud en usuarios reales ni por intent. Su protocolo y cobertura lingüística difieren del benchmark de desarrollo.

Fuentes: [holdout congelado](../../data/evaluation/nlu_holdout_v1_2026-12-27.csv), [predicciones](../../results/public/holdout_v1_predictions_2026-12-27.csv), [validación por ejecución](../../results/public/holdout_v1_run_validation_2026-12-27.csv) y [experimento 14](14_holdout_evaluation.es.md).

## 4. QA conversacional más allá de la coincidencia de intents

![Resultados de la rúbrica por denominador aplicable, puntuación estricta y turnos críticos](figures/04_conversational_qa.es.png)

Se aprobaron los 25 controles de intent de referencia y seis de página; dos controles de intent y 21 de página eran de observación. Sin embargo, solo 8/27 turnos aprobaron todas las dimensiones aplicables y solo dos de 13 escenarios aprobaron todos los turnos previstos. La orientación humana requerida fue adecuada en 2/8 turnos aplicables. En cinco turnos críticos de cuatro escenarios faltó orientación requerida en situaciones sensibles; no se observaron acciones prohibidas ni divulgaciones. El eje de límites/privacidad/seguridad mide el respeto observado de límites de respuesta en esta muestra, no seguridad general. Las valoraciones fueron asistidas por IA y revisadas/aprobadas por la autora, no una evaluación de anotadores independientes. Webhooks deshabilitados; no se evaluó fulfillment efectivo, transferencias reales, frontend ni integraciones.

Fuentes: [rúbrica congelada](../../data/evaluation/conversational_qa_rubric_2026-12-27.es.md), [traducción inglesa](../../data/evaluation/conversational_qa_rubric_2026-12-27.md), [anotaciones por turno](../../results/public/conversational_qa_v1_annotations_2026-12-27.csv), [resumen por escenario](../../results/public/conversational_qa_v1_scenario_summary_2026-12-27.csv) y [experimento 15](15_conversational_qa.es.md).

## 5. Trayectoria de los quince experimentos

| Experimento | Aporte | Resultado observado o decisión |
|---|---|---|
| [01 — Baseline inicial](01_initial_baseline.es.md) | Construcción del benchmark cuantitativo | 25/52 (48,08 %); conjunto de desarrollo, no holdout |
| [02 — Optimización de frases](02_training_phrase_optimization.es.md) | Variantes lingüísticas focalizadas y control de regresiones | Draft histórico alcanzó 31/52; mejoras locales no garantizaron mejoras globales |
| [03 — Auditoría de anotaciones](03_entity_annotation_audit.es.md) | Detección de entidades de sistema inadecuadas y análisis de uso | Eliminación posterior: 36/52 → 32/52 en draft; causalidad no aislada |
| [04 — Checkpoints/reproducibilidad](04_checkpoint_reproducibility.es.md) | Respaldos, fijación de versión, identificación de error del runner | Cuatro archivos atribuidos erróneamente a V2/V3 excluidos; runners corregidos |
| [05 — Evaluación contextualizada](05_contextualized_evaluation.es.md) | Preparación multiturn según página | V1 31/52 → 35/52 bajo protocolo corregido |
| [06 — Variabilidad entre versiones](06_cross_version_variability.es.md) | Réplicas de configuración de referencia | 128/208; 27 siempre correctos, 9 variables, 16 siempre incorrectos |
| [07 — Contacto humano +3](07_contact_person_experiment.es.md) | Intervención controlada con paráfrasis | 128/208; sin mejora neta; no promovida |
| [08 — Horario de atención +3](08_attention_schedule_experiment.es.md) | Variantes controladas de horario | 124/208; no promovida |
| [09 — Control de migración Gemini](09_gemini_migration.es.md) | Control reportado de estabilidad NLU antes/después | Cuatro runs 35/52; no equivale a funciones generativas |
| [10 — Auditoría global de duplicados](10_duplicate_training_phrase_audit.es.md) | Duplicados exactos/normalizados y probes de ámbito de rutas | 426 frases, 36 intents, 7 grupos, 52 pruebas objetivo |
| [11 — Análisis de frontera documental](11_documentation_intent_boundary_analysis.es.md) | Probes semánticos y de contexto en solo lectura | 100 targets; contexto probado no corrigió las 12 combinaciones caso objetivo/versión |
| [12 — Refinamiento de frontera documental](12_documentation_intent_boundary_refinement.es.md) | Cuatro réplicas candidatas con verificación estructural | 136/208, pero TU023 4/4 → 0/4; no promovida |
| [13 — Análisis de certificados/entrega](13_certificate_delivery_boundary_analysis.es.md) | Diagnóstico controlado de frontera semántica | 64 pruebas; regresión reproducida; fin de optimización exploratoria |
| [14 — Holdout congelado](14_holdout_evaluation.es.md) | Evaluación sintética de targets no vistos | 15/40 en ambos runs; 22 NO_MATCH inesperados dentro del dominio |
| [15 — Conversational QA](15_conversational_qa.es.md) | Rúbrica congelada de respuesta y anotación cualitativa revisada | 8/27 turnos estrictos, 2/13 escenarios estrictos, 5 turnos críticos |

## Visualización reproducible y limitaciones

El [generador de figuras en Python](../../scripts/build_results_visualizations.py) lee inventarios y CSV públicos, comprueba denominadores, etiquetas de versión, recuentos de repeticiones, coherencia por caso documental, tipos de coincidencia de holdout y agregación QA revisada. Contrasta los recuentos usados por cada gráfico con los resultados experimentales registrados; no verifica de nuevo todos los resultados privados originales, el estado del agente alojado ni los juicios semánticos. Los validadores públicos de los experimentos 14 y 15 complementan estas comprobaciones con verificaciones de integridad más detalladas.

Desde la raíz del repositorio, con matplotlib instalado:

```cmd
python scripts/build_results_visualizations.py --check-only
python scripts/build_results_visualizations.py
```

El primer comando solo valida datos; el segundo escribe ocho PNG (cuatro temas × dos idiomas) en `docs/experiments/figures/`. La apariencia visual puede variar ligeramente entre versiones de Matplotlib y fuentes. No se modifican los datos, puntuaciones ni conjuntos congelados. Los gráficos no agregan medidas de denominadores diferentes, no estiman incertidumbre a partir de observaciones dependientes ni representan rendimiento en producción. V1 se conserva como referencia; las mejoras futuras propuestas se centran en aclaraciones accionables, recuperación, orientación humana y límites explícitos, no son cambios implementados.

**Aporte al portafolio:** el proyecto demuestra diseño de evaluación, QA lingüístico en español, evaluación versionada vía API, auditoría de datos, controles experimentales, rechazo basado en evidencias de regresiones y distinción entre coincidencia NLU y utilidad de respuesta.
