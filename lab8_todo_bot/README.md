# Лабораторна робота 8. Telegram-бот «Планувальник завдань» (aiogram 3)

## Структура
```
main.py            # точка входу
config.py          # завантаження токена з .env
states.py          # FSM-стани
keyboards.py       # reply/inline клавіатури
storage.py         # сховище завдань у пам'яті
handlers/
  common.py        # /start, /help, /cancel
  tasks.py         # додавання, перегляд, виконання, видалення
  fallback.py      # відповідь на невідомі повідомлення
```

## Запуск
1. `python -m venv venv` і активувати
2. `pip install -r requirements.txt`
3. Скопіювати `.env.example` у `.env` і вписати токен від @BotFather
4. `python main.py`

Токен лежить лише в `.env`, який додано до `.gitignore`.
