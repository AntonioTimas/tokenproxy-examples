"""
Минимальный AI Telegram-бот на одном API-ключе TokenProxy:
- /start — справка
- /img <промпт> — генерация фото в Nano Banana 3 (или FLUX 2 Pro)
- Любое текстовое сообщение — ответ LLM (Gemini / Claude / OpenAI / DeepSeek)

Установка: pip install aiogram openai
"""
import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from openai import AsyncOpenAI

ai = AsyncOpenAI(
    api_key=os.environ["TOKENPROXY_API_KEY"],
    base_url=os.getenv("TOKENPROXY_BASE_URL", "https://tokenproxy.ru/api/v1"),
)
bot = Bot(token=os.environ["TELEGRAM_BOT_TOKEN"])
dp = Dispatcher()


@dp.message(Command("start"))
async def cmd_start(msg: types.Message):
    await msg.answer("Привет! Пиши любой вопрос для LLM или команду /img <описание картинки>.")


@dp.message(Command("img"))
async def cmd_img(msg: types.Message):
    prompt = (msg.text or "").removeprefix("/img").strip()
    if not prompt:
        return await msg.answer("Укажите описание, например: /img кот-космонавт в стиле неон")
    wait = await msg.answer("Генерирую изображение...")
    res = await ai.images.generate(
        model="google/nano-banana-3",
        prompt=prompt,
        extra_body={"aspect_ratio": "1:1", "image_resolution": "1K"},
    )
    await msg.answer_photo(res.data[0].url, caption=f"Готово · {prompt[:120]}")
    await wait.delete()


@dp.message()
async def on_text(msg: types.Message):
    if not msg.text:
        return
    res = await ai.chat.completions.create(
        model="google/gemini-3.8-flash",
        messages=[{"role": "user", "content": msg.text}],
    )
    await msg.answer(res.choices[0].message.content or "Пустой ответ")


if __name__ == "__main__":
    asyncio.run(dp.start_polling(bot))
