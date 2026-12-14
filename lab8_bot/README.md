# Лабораторна 8: Telegram-бот "Автомобілі"

## Запуск
1. Створіть бота в @BotFather (команда /newbot) і скопіюйте токен.
2. Скопіюйте файл `.env.example`, назвіть копію `.env` і вставте токен після `BOT_TOKEN=`.
3. `pip install -r requirements.txt`
4. `python main.py`

## Структура
- `main.py` - запуск і підключення роутерів
- `config.py` - читання токена з `.env`
- `data.py` - списки та словники
- `keyboards.py` - кнопки
- `handlers/start.py` - /start, /help, /cancel
- `handlers/catalog.py` - каталог авто
- `handlers/calculator.py` - калькулятор пального
- `handlers/other.py` - невідомі повідомлення

## Захист токена
Токен зберігається тільки у файлі `.env`, який вказаний у `.gitignore` і не потрапляє на GitHub.
