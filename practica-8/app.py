import gradio as gr
from transformers import pipeline

clasificador = pipeline(
    "image-classification",
    model="google/mobilenet_v2_1.0_224"
)

def clasificar(imagen):
    resultados = clasificador(imagen, top_k=3)
    return {r["label"]: r["score"] for r in resultados}

demo = gr.Interface(
    fn=clasificar,
    inputs=gr.Image(type="pil"),
    outputs=gr.Label(num_top_classes=3),
    title="¿Qué hay en la foto?",
    description="Clasificador de imágenes usando MobileNetV2",
    examples=[
        ["ejemplos/mi-foto.jpg"],
        ["ejemplos/carro.jpg"]
    ]
)

demo.launch(share=True)