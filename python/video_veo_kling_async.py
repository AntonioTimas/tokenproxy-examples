"""
Асинхронная генерация видео через TokenProxy Media API (POST /api/v1/media):
Google Veo 3.1 Fast, Gemini Omni 1.2 Flash, Kling 4.0 Flash/Pro, Seedance 2.5.
При ошибке генерации с баланса списывается 0 ₽.

Документация: https://tokenproxy.ru/veo-api · https://tokenproxy.ru/kling-api
"""
import os
import time
import requests

API_BASE = os.getenv("TOKENPROXY_BASE_URL", "https://tokenproxy.ru/api/v1")
HEADERS = {"Authorization": f"Bearer {os.environ['TOKENPROXY_API_KEY']}"}

create_res = requests.post(
    f"{API_BASE}/media",
    headers=HEADERS,
    json={
        "model": "google/veo-3.1-fast",
        "input": {
            "prompt": "Кинематографичный плавный пролёт камеры над чашкой свежего эспрессо на тёмном камне, пар в контровом свете, 1080p",
            "aspect_ratio": "9:16",
            "duration": 5,
        },
        # Опционально: "callBackUrl": "https://your-service.ru/webhooks/tokenproxy"
    },
    timeout=60,
)
create_res.raise_for_status()
job = create_res.json()
job_id = job["id"]
print(f"Задача создана: {job_id} (резерв: {job.get('reserved_rub')} ₽)")

while True:
    time.sleep(5)
    status_res = requests.get(f"{API_BASE}/media/{job_id}", headers=HEADERS, timeout=30)
    status_res.raise_for_status()
    data = status_res.json()
    print("Статус:", data["status"])
    if data["status"] == "completed":
        print("Готово! Списано:", data["cost_rub"], "₽")
        print("URL:", data["result_urls"])
        break
    if data["status"] == "failed":
        print("Ошибка (списано 0 ₽):", data.get("error"))
        break
