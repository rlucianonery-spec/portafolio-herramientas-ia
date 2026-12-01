import gradio as gr
import pandas as pd

with gr.Blocks(title="Catálogo de 10 Componentes de Gradio") as demo:
    gr.Markdown("# Catálogo de 10 Componentes de Gradio")
    
    with gr.Tab("1. Slider (Entrada)"):
        gr.Slider(1, 10, value=3, step=1, label="Top-k respuestas")
    with gr.Tab("2. Number (Entrada)"):
        gr.Number(value=42, label="Semilla aleatoria (Seed)")
    with gr.Tab("3. Checkbox (Entrada)"):
        gr.Checkbox(value=True, label="Activar modo preciso")
    with gr.Tab("4. Radio (Entrada)"):
        gr.Radio(["Rápido", "Balanceado", "Preciso"], value="Balanceado", label="Modo de inferencia")
    with gr.Tab("5. Dropdown (Entrada)"):
        gr.Dropdown(["GPT", "Gemini", "Llama"], value="Gemini", label="Modelo base")
    with gr.Tab("6. CheckboxGroup (Entrada)"):
        gr.CheckboxGroup(["Resumen", "Traducción", "Sentimiento"], label="Tareas a ejecutar")
    with gr.Tab("7. Audio (Entrada/Salida)"):
        gr.Audio(label="Entrada o salida de voz")
    with gr.Tab("8. Dataframe (Salida)"):
        df = pd.DataFrame({"Clase": ["Perro", "Gato"], "Confianza": [0.92, 0.08]})
        gr.Dataframe(value=df, label="Resultados tabulares")
    with gr.Tab("9. JSON (Salida)"):
        gr.JSON(value={"prediccion": "gato", "probabilidad": 0.95}, label="Respuesta estructurada API")
    with gr.Tab("10. Code (Salida)"):
        gr.Code(value="print('Hola IA')", language="python", label="Código generado")

if __name__ == "__main__":
    demo.launch()
