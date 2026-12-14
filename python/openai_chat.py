"""
Единый OpenAI-совместимый клиент TokenProxy:
вызов моделей OpenAI, Anthropic Claude, Google Gemini и DeepSeek через один ключ в рублях.
Документация: https://tokenproxy.ru/docs
"""
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["TOKENPROXY_API_KEY"],
    base_url=os.getenv("TOKENPROXY_BASE_URL", "https://tokenproxy.ru/api/v1"),
)

# 1. Обычный запрос
resp = client.chat.completions.create(
    model="anthropic/claude-sonnet-5.5",
    messages=[
        {"role": "system", "content": "Отвечай кратко и по делу на русском."},
        {"role": "user", "content": "Назови 3 главных правила проектирования отказоустойчивого REST API."},
    ],
    temperature=0.3,
)
print(resp.choices[0].message.content)

# 2. SSE-стриминг (работает для любой LLM из каталога https://tokenproxy.ru/models)
print("\n--- Streaming (google/gemini-3.8-flash) ---")
stream = client.chat.completions.create(
    model="google/gemini-3.8-flash",
    stream=True,
    messages=[{"role": "user", "content": "Напиши короткий SQL-запрос для поиска дублей по email."}],
)
for chunk in stream:
    delta = chunk.choices[0].delta.content if chunk.choices else None
    if delta:
        print(delta, end="", flush=True)
print()
