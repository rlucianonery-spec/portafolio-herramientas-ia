# Actividad Extra Parcial II: Diez componentes de Gradio

App catálogo desarrollada con `gr.Blocks` y pestañas (`gr.Tab`) mostrando 10 componentes distintos de Gradio.

![Captura de la app](captura.png)

| # | Componente | Entrada o salida | Para qué sirve | En qué proyecto de IA lo usarías | Ejemplo de código |
|---|---|---|---|---|---|
| 1 | `gr.Slider` | Entrada | Elegir un número deslizando una barra dentro de un rango | Ajustar la temperatura o el Top-k de un LLM | `gr.Slider(1, 10, value=3, label="Top-k")` |
| 2 | `gr.Number` | Entrada | Ingresar un valor numérico exacto | Definir la semilla aleatoria (*seed*) en generación de imágenes | `gr.Number(value=42, label="Seed")` |
| 3 | `gr.Checkbox` | Entrada | Activar o desactivar una opción booleana | Habilitar un filtro de seguridad o modo de alta precisión | `gr.Checkbox(value=True, label="Activar")` |
| 4 | `gr.Radio` | Entrada | Seleccionar una única opción entre varias visibles | Elegir el tamaño del modelo a usar (Small, Medium, Large) | `gr.Radio(["Small", "Large"], label="Modelo")` |
| 5 | `gr.Dropdown` | Entrada | Seleccionar una opción desde un menú desplegable | Elegir el idioma destino en una app de traducción | `gr.Dropdown(["Español", "Inglés"], label="Idioma")` |
| 6 | `gr.CheckboxGroup` | Entrada | Seleccionar múltiples opciones simultáneamente | Elegir qué análisis aplicar a un texto (resumen, entidades, tono) | `gr.CheckboxGroup(["Resumen", "Tono"], label="Tareas")` |
| 7 | `gr.Audio` | Entrada / Salida | Grabar, subir o reproducir archivos de audio | Transcripción de voz a texto con Whisper o síntesis de voz | `gr.Audio(label="Audio")` |
| 8 | `gr.Dataframe` | Salida | Mostrar datos organizados en filas y columnas | Presentar el historial de predicciones o métricas de un dataset | `gr.Dataframe(value=df, label="Resultados")` |
| 9 | `gr.JSON` | Salida | Visualizar estructuras de datos clave-valor formateadas | Mostrar la respuesta cruda de una API de visión o NLP | `gr.JSON(value={"clase": "gato"}, label="JSON")` |
| 10 | `gr.Code` | Salida | Mostrar bloques de código con resaltado de sintaxis | Asistente de programación que devuelve scripts en Python | `gr.Code(value="print('Hola')", language="python")` |
