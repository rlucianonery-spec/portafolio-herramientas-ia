import os
import time
from pathlib import Path

import gradio as gr
import spaces
from transformers import pipeline

DISPOSITIVO = "cuda" if os.getenv("SPACES_ZERO_GPU") else "cpu"

clasificador = pipeline(
    "image-classification",
    model="google/mobilenet_v2_1.0_224",
    device=DISPOSITIVO
)

@spaces.GPU
def clasificar(imagen):
    inicio = time.perf_counter()

    resultados = clasificador(imagen, top_k=3)

    segundos = time.perf_counter() - inicio

    etiquetas = {
        r["label"]: r["score"]
        for r in resultados
    }

    return etiquetas, f"{segundos:.2f} s"


demo = gr.Interface(
    fn=clasificar,
    inputs=gr.Image(type="pil"),
    outputs=[
        gr.Label(num_top_classes=3),
        gr.Textbox(label="Tiempo")
    ],
    title="¿Qué hay en la foto?",
    description="Clasificador de imágenes usando MobileNetV2"
)

demo.launch(share=true)
