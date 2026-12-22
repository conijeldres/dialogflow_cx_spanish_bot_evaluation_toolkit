# Duplicados globales de training phrases y pruebas contextuales

[Versión en inglés](10_duplicate_training_phrase_audit.md) | [Inicio del proyecto](../../README.es.md) | [Índice de experimentos](README.es.md)

Registro retrospectivo, 17-12-2026. Las métricas proceden del inventario local; las observaciones por caso, de los logs de ejecución y auditoría compartidos previamente, salvo indicación contraria. Véase el [inventario de evidencia](evidence_inventory_2026-12-17.csv). Los CSV originales y el estado del agente no se han inspeccionado de forma independiente durante esta sesión de documentación.

## Auditoría de solo lectura (17-12-2026)

36 intents, 426 frases no vacías, 5 grupos exactos y 2 normalizados (15 filas de miembros de grupos). Normalización: Unicode NFKC, casefold, reducción de espacios, eliminación de puntuación exterior sin quitar tildes. Cada grupo requiere múltiples IDs de intents. La auditoría encontró 9 comparaciones con ámbitos compartidos, 8 pares únicos porque G3/G5 comparan el mismo par. Los grupos globales comparten 12 estados y los contextuales solo Seleccionar profesional entrevista.

| ID | Frase | Intent seleccionado desde Start Page | Ámbitos compartidos |
|---|---|---|---:|
| G1 | Necesito apoyo para mi hijo | Servicios de apoyo | 12 |
| G2 | Necesito entregar un certificado | Entrega de documentos | 12 |
| G3 | Necesito saber el horario de atención | Horarios | 12 |
| G4 | Quiero saber qué documentos piden | Documentos requeridos | 12 |
| G5 | ¿A qué hora atienden? | Horarios | 12 |
| G6 | Quiero hablar con convivencia escolar | Contacto convivencia escolar | 1 |
| G7 | Quiero hablar con la orientadora | Contacto orientación | 1 |

## Pruebas controladas

V1/V4/V5/V6; 13 condiciones por versión (nueve puestas desde Start, incluyendo variantes mayúsculas/minúsculas, cuatro contextuales); 52 pruebas objetivo realizadas y 16 turnos de preparación validados. Las 13 condiciones coincidieron entre versiones, con confianza reportada 1,0. En la página de entrevista, ambas variantes de capitalización de G6 y G7 llevaron al intent y página de entrevista correspondiente (8/8 por grupo), en vez del intent de contacto que coincidió en Start Page.

La concordancia de frases exactas no es exactitud de paráfrasis inéditas; confianza 1 no demuestra corrección semántica. Conservar duplicados contextuales por ahora e investigar límites de intents globales. Próximo diagnóstico de solo lectura: Documentación vs Documentos requeridos (TU022, TU024, TU025 fueron incorrectos de forma persistente en referencias), revisar fulfillment, anotaciones y ámbito antes de una edición aislada. Esta auditoría no modificó frases de entrenamiento.

Evidencia: `results/global_training_phrase_duplicates_2026-12-17.csv`, `results/duplicate_training_phrase_probes_2026-12-17.csv`; `src/audit_global_training_phrase_duplicates.py`, `src/audit_duplicate_intent_scopes.py`, `src/probe_duplicate_training_phrases.py`. Los conteos de ámbito proceden de la auditoría textual compartida; indican coexistencia potencial, no cumplimiento de condiciones ni accesibilidad real.

**Acceso a la evidencia publicada:** [predicciones por caso](../../results/public/nlu_predictions.csv) · [resumen por ejecución](../../results/public/nlu_run_summary.csv) · [guía de evidencias](../../results/public/README.es.md). Las referencias originales a CSV, logs y scripts históricos de los informes identifican artefactos locales; no todos se publican. Véanse los [miembros de grupos duplicados](../../results/public/duplicate_group_members.csv) y las [pruebas de duplicados](../../results/public/duplicate_probes.csv).
