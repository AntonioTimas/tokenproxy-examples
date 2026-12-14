# TokenProxy Examples — Единый AI API для 409+ нейросетей в России (без VPN, в рублях)

[![Website](https://img.shields.io/badge/Website-tokenproxy.ru-4F8FE6)](https://tokenproxy.ru)
[![Models](https://img.shields.io/badge/Models-409%2B-34D399)](https://tokenproxy.ru/models)
[![OpenAI Compatible](https://img.shields.io/badge/OpenAI%20SDK-Compatible-111114)](https://tokenproxy.ru/docs)
[![Anthropic Native](https://img.shields.io/badge/Claude%20Code-%2Fv1%2Fmessages-D97757)](https://tokenproxy.ru/claude-code)

Готовые шаблоны и примеры интеграции с единым API-шлюзом [**TokenProxy**](https://tokenproxy.ru) на Python, Node.js, cURL, Bash (Claude Code), Telegram-ботах и n8n.

- **409+ моделей в одном ключе:** OpenAI, Anthropic Claude, Google Gemini, DeepSeek, Qwen, xAI Grok, Google Veo 3.1, Gemini Omni Flash, Kling 4.0, Nano Banana 3, FLUX 2 Pro, Suno v5, ElevenLabs, YandexGPT и GigaChat (152-ФЗ).
- **До −41% дешевле официальных API:** оптовые квоты, pay-as-you-go в рублях (₽), без ежемесячных подписок и сгорания баланса.
- **0 ₽ при ошибке:** атомарный биллинг (`HOLD → CAPTURE / RELEASE`) мгновенно возвращает резерв при любом сбое или таймауте модели.
- **Оплата в РФ без VPN:** карты МИР/Visa/MC, СБП от 100 ₽ (ЮKassa с чеком 54-ФЗ) и расчётный счёт ООО/ИП с УПД по ЭДО.

---

## Быстрый старт (1 минута)

1. Получите API-ключ в консоли: [tokenproxy.ru/dashboard](https://tokenproxy.ru/dashboard)
2. Скопируйте `.env.example` в `.env` и подставьте ваш ключ:

```bash
cp .env.example .env
export TOKENPROXY_API_KEY="tp_live_your_key"
```

### Базовые эндпоинты

| Протокол | Base URL / Endpoint | Поддерживаемые клиенты |
|---|---|---|
| **OpenAI Chat / Responses / Embeddings** | `https://tokenproxy.ru/api/v1` | OpenAI Python/JS SDK, Cursor, Cline, Roo Code, LangChain, n8n, Open WebUI |
| **Anthropic Messages (Native)** | `https://tokenproxy.ru/api` | **Claude Code**, Anthropic SDK (`/api/v1/messages`) |
| **OpenAI Images (Sync)** | `POST https://tokenproxy.ru/api/v1/images/generations` | `client.images.generate(...)` — Nano Banana 3, FLUX 2 Pro, GPT Image 2.5 |
| **Async Media API (Video / Music / 3D)** | `POST https://tokenproxy.ru/api/v1/media` | Veo 3.1, Gemini Omni Flash, Kling 4.0, Seedance, Suno v5 + вебхуки `callBackUrl` |

---

## Примеры в этом репозитории

| Файл | Что делает |
|---|---|
| [`python/openai_chat.py`](./python/openai_chat.py) | Чат и SSE-стриминг с переключением моделей одной строкой (OpenAI, Claude, Gemini, DeepSeek) |
| [`python/images_nano_banana_flux.py`](./python/images_nano_banana_flux.py) | Синхронная генерация фото в **Nano Banana 3** и **FLUX 2 Pro** через стандартный `client.images.generate()` |
| [`python/video_veo_kling_async.py`](./python/video_veo_kling_async.py) | Асинхронная генерация видео в **Google Veo 3.1 Fast** / **Kling 4.0** с polling и вебхуком |
| [`python/telegram_bot_suno_nano_banana.py`](./python/telegram_bot_suno_nano_banana.py) | Минимальный Telegram-бот (`aiogram 3`): чат + генерация фото + генерация песен **Suno v5** |
| [`claude-code/setup.sh`](./claude-code/setup.sh) | Подключение **Claude Code** из РФ без VPN в 2 переменные окружения |
| [`n8n/tokenproxy-workflow.json`](./n8n/tokenproxy-workflow.json) | Готовый JSON-воркфлоу для импорта в **n8n** |

---

## Полезные ссылки

- [Каталог 409+ моделей и цены в ₽](https://tokenproxy.ru/models)
- [Онлайн-калькулятор стоимости API в рублях](https://tokenproxy.ru/calculators/token-price)
- [Бесплатный счётчик токенов текста в ₽](https://tokenproxy.ru/tools/token-counter)
- [Подключение Claude Code в России без VPN](https://tokenproxy.ru/claude-code)
- [Документация API](https://tokenproxy.ru/docs) · [Машиночитаемый прайс (`/pricing.md`)](https://tokenproxy.ru/pricing.md) · [`/llms.txt`](https://tokenproxy.ru/llms.txt)

## License

MIT
