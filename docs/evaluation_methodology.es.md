# Metodología de evaluación

[Versión en inglés](evaluation_methodology.md) | [Inicio del proyecto](../README.es.md)

## Proyecto

Dialogflow CX Spanish Bot Evaluation Toolkit

## Propósito

Esta metodología define cómo se evalúa el School Support Assistant en calidad NLU, extracción de entidades, routing conversacional, fallback, escalamiento, privacidad y utilidad para el usuario.

La evaluación combina análisis cuantitativo y cualitativo.

El objetivo no es únicamente medir si el bot selecciona el intent esperado, sino también observar si el comportamiento conversacional completo es adecuado, seguro y útil.

## Niveles de evaluación

El proyecto evalúa el bot en tres niveles:

1. Evaluación NLU
2. Evaluación de entidades y parámetros
3. QA conversacional

Estos niveles se analizan de forma independiente y también pueden combinarse para comprender el desempeño conversacional de extremo a extremo.

---

## 1. Evaluación NLU

### Objetivo

Medir si el sistema identifica correctamente la intención esperada a partir de utterances en español.

### Datos utilizados

La evaluación utiliza:

- `training_phrases_es.jsonl`
- `test_utterances_es.jsonl`

Las training phrases se utilizan para definir el espacio de intents.

El diseño inicial distingue frases de entrenamiento de expresiones de prueba. El benchmark de 52 casos se reutilizó durante el desarrollo; no es un holdout independiente.

### Diseño del set de prueba

El set incluye:

- paráfrasis no vistas;
- español formal e informal;
- variación léxica chilena;
- solicitudes abreviadas;
- variaciones ortográficas menores;
- sujetos implícitos;
- utterances ambiguas;
- fronteras entre intents similares;
- solicitudes sensibles;
- solicitudes fuera de alcance;
- solicitudes explícitas de atención humana.

### Métrica principal

#### Intent Accuracy

Mide la proporción de utterances de prueba en las que el intent predicho coincide con el intent esperado.

```text
Intent Accuracy =
predicciones correctas / total de utterances
```

## 2. Protocolo NLU automatizado utilizado en los experimentos

El insumo operativo es el [plan contextualizado](../data/evaluation/nlu_test_plan_contextualized.csv), con 52 casos: 48 single-turn y 4 multiturn (TU014, TU015, TU017 y TU021). El plan original se conserva en [nlu_test_set.csv](../data/evaluation/nlu_test_set.csv). El [runner parametrizado por versión](../src/nlu_runner_version_param.py) inicia una sesión nueva por caso y deshabilita los webhooks. En casos multiturn, la preparación y el turno objetivo comparten sesión.

La métrica implementada compara el intent final con el esperado, incluyendo los casos cuyo resultado esperado es NO_MATCH. Registra la página activa y la preparación, pero no exige que ambas sean correctas para asignar un acierto. La evaluación de entidades, páginas, escalamiento, privacidad y utilidad pertenece a capas de QA complementarias; no debe inferirse su resultado a partir de la exactitud de intent.

Las comparaciones experimentales contrastan el mismo conjunto por versión, con repeticiones y análisis caso a caso. El [caso de estudio](experiments/README.es.md) documenta el cambio metodológico y sus limitaciones. Las [evidencias públicas](../results/public/README.es.md) permiten revisar las predicciones y los recuentos sin acceder al agente privado.
