# Actividad Extra Parcial III (Opción B): Dos modelos en una app

Aplicación en Gradio que integra clasificación de imágenes con **MobileNetV2** y traducción automática neuronal del inglés al español con **Helsinki-NLP/opus-mt-en-es**.

![Captura de la app](captura.png)

## Cómo ejecutarla
1. Instalar dependencias: `pip install -r requirements.txt`
2. Ejecutar la aplicación: `python app.py`
3. Abrir la URL local que muestra la terminal y subir una imagen.

## Modelos utilizados

| Modelo | Identificador | Tarea | Licencia |
|---|---|---|---|
| MobileNetV2 | `torchvision.models.mobilenet_v2` | Clasificación de imágenes (ImageNet-1K) | BSD-3-Clause |
| Opus-MT EN-ES | `Helsinki-NLP/opus-mt-en-es` | Traducción automática (Inglés a Español) | CC-BY-4.0 |

## Análisis de tres traducciones erróneas o literales

1. **`tiger cat` → `tigre gato`:** El modelo traduce palabra por palabra de forma literal sin invertir el orden sintáctico sustantivo-adjetivo propio del español (*gato atigrado*), porque recibe etiquetas aisladas sin contexto oracional.
2. **`golden retriever` → `recuperador dorado`:** Al ser el nombre propio de una raza de perro, debería mantenerse sin traducir; sin embargo, el traductor interpreta *retriever* como el verbo/sustantivo derivado de *retrieve* (recuperar).
3. **`desktop computer` → `ordenador de sobremesa` / `mouse` → `ratón`:** En etiquetas cortas sin contexto de dominio tecnológico, el modelo tiende a traducir de manera literal o con regionalismos distintos al español técnico habitual.
