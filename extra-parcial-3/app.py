import gradio as gr
import torch
from torchvision import models
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

weights = models.MobileNet_V2_Weights.DEFAULT
img_model = models.mobilenet_v2(weights=weights)
img_model.eval()
preprocess = weights.transforms()
categories = weights.meta["categories"]

traductor_id = "Helsinki-NLP/opus-mt-en-es"
tokenizer = AutoTokenizer.from_pretrained(traductor_id)
trans_model = AutoModelForSeq2SeqLM.from_pretrained(traductor_id)

def traducir_a_espanol(texto):
    inputs = tokenizer(texto, return_tensors="pt", padding=True)
    outputs = trans_model.generate(**inputs, max_new_tokens=40)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)

def clasificar_y_traducir(imagen):
    if imagen is None:
        return {}, ""
    img_t = preprocess(imagen).unsqueeze(0)
    with torch.no_grad():
        probs = torch.nn.functional.softmax(img_model(img_t)[0], dim=0)
    top5_prob, top5_catid = torch.topk(probs, 5)
    resultados_en = {categories[top5_catid[i]]: float(top5_prob[i]) for i in range(5)}
    mejor_en = categories[top5_catid[0]]
    mejor_es = traducir_a_espanol(mejor_en)
    return resultados_en, f"{mejor_en}  -->  {mejor_es}"

demo = gr.Interface(
    fn=clasificar_y_traducir,
    inputs=gr.Image(type="pil", label="Sube una imagen"),
    outputs=[
        gr.Label(num_top_classes=5, label="Predicciones (Inglés)"),
        gr.Textbox(label="Etiqueta más probable traducida al Español")
    ],
    title="Clasificador MobileNetV2 + Traductor EN-ES"
)

if __name__ == "__main__":
    demo.launch()
