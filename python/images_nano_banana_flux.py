"""
Синхронная генерация изображений через OpenAI-совместимый POST /api/v1/images/generations:
- google/nano-banana-3 (идеальный русский текст и карточки WB/Ozon)
- black-forest-labs/flux-2-pro (предметная фотосъёмка и фотореализм)
- openai/gpt-image-2.5 (дизайн и прозрачный фон)

Документация: https://tokenproxy.ru/nano-banana-api · https://tokenproxy.ru/flux-api
"""
import os
import urllib.request
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["TOKENPROXY_API_KEY"],
    base_url=os.getenv("TOKENPROXY_BASE_URL", "https://tokenproxy.ru/api/v1"),
)

res = client.images.generate(
    model="google/nano-banana-3",
    prompt="Студийное фото матового чёрного термоса на тёмном базальте, мягкий контровой свет, минимализм",
    extra_body={
        "aspect_ratio": "1:1",
        "image_resolution": "1K",
    },
)

image_url = res.data[0].url
print("Готовое изображение:", image_url)
urllib.request.urlretrieve(image_url, "output_nano_banana.png")
print("Сохранено в output_nano_banana.png")
