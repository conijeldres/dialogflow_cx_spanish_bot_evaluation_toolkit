# Bilingual technical glossary

[Versión en español](glossary.es.md) | [Project home](../README.md) | [Experiment index](experiments/README.md)

Working definitions for this project. English technical terms are retained where they correspond to labels, field names or platform concepts.

| English | Español | Definition |
|---|---|---|
| Intent | Intención (intent) | User goal represented by a classification label. |
| Training phrase | Frase de entrenamiento | Example utterance associated with an intent. |
| Utterance | Expresión de usuario | Text presented as a training example or test input; the role depends on the dataset. |
| Entity / parameter | Entidad / parámetro | An entity defines a category of extractable information; a parameter stores a named value used in a conversation. |
| Annotation | Anotación | Marked phrase segment associated with a parameter or entity type in training data. |
| Flow / page | Flujo / página | Conversation structure and state within the agent. |
| Transition route / intent scope | Ruta de transición / ámbito de intent | Route that can become eligible in a conversational state; shared scope indicates potential competition, not guaranteed matching. |
| Fallback / NO_MATCH | Fallback / ausencia de coincidencia | Fallback is a handling behavior; NO_MATCH is the benchmark label for responses without a named intent match. An expected NO_MATCH can be correct. |
| Single-turn / multiturn | Un turno / varios turnos | One input in a fresh session, or setup and target inputs sharing a session. |
| Intent accuracy | Exactitud de intent | Correct final-intent predictions divided by all evaluated benchmark cases. |
| Precision / recall / F1 | Precisión / exhaustividad / F1 | For an intent class: TP/(TP+FP), TP/(TP+FN), and their harmonic mean, respectively. These are distinct from accuracy. |
| Confidence | Confianza | Reported match score; it is not assumed to be a calibrated probability of correctness. |
| Development benchmark | Benchmark de desarrollo | Fixed set consulted during iterative improvement; in this project, 52 cases. |
| Holdout | Conjunto de prueba independiente | Evaluation data kept separate from development decisions. |
| Version / replica | Versión / réplica | A saved flow version; independently created versions can be compared across otherwise matching documented configurations. |
| Repeatability / cross-version variability | Repetibilidad / variabilidad entre versiones | Agreement across repeated queries to a version, versus differences across version artifacts. |
| Improvement / regression | Mejora / regresión | Incorrect-to-correct and correct-to-incorrect transitions for the same test case. |
| Controlled probe | Prueba controlada (probe) | Targeted diagnostic query used to test a particular hypothesis, not a replacement for the global benchmark. |
| Duplicate group | Grupo de duplicados | Identical or normalized training expressions occurring across more than one intent. |
| SHA-256 / evidence inventory | SHA-256 / inventario de evidencias | Cryptographic fingerprint and manifest used to check the integrity of source artifacts, not to prove independent trials. |

Internal references: [methodology](evaluation_methodology.md), [metrics](evaluation_metrics.md), [public evidence](../results/public/README.md).
