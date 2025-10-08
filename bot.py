import asyncio
import random
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo

# ====== НАСТРОЙКИ ======
TOKEN = "8098229049:AAHtpkYnz_hrN3zV3ojZy-GG89NoyiSNzqQ"

# ====== СПИСОК ВСЕХ ВОЗМОЖНЫХ КЛЕТОК ======
BINGO_CELLS = [
    "Заварил улун", "Пролил чай", "Сделал фото кружки", "Поспорил о пуэре", "Пил с лимоном",
    "Новый чайник", "Добавил мёд", "Кто-то сказал «терпкость»", "Попробовал холодный завар", "Запостил мем",
    "Понюхал сухой лист", "Устроил чаепитие", "Выпил 5 кружек подряд", "Обсудил пролив", "Забыл чайник на плите",
    "Добавил молоко", "Нашёл новый вкус", "Сравнил с кофе", "Пил зелёный чай", "Почувствовал умиротворение"
]

# ====== СОЗДАЁМ БОТА ======
bot = Bot(token=TOKEN)
dp = Dispatcher()

# ====== ФУНКЦИИ ======
def generate_bingo_card():
    """Создаёт случайные 25 ячеек"""
    return random.sample(BINGO_CELLS, 25)

@dp.message(F.text == "/start")
async def start_cmd(message: types.Message):
    user_id = message.from_user.id
    username = message.from_user.username or message.from_user.first_name

    # Генерируем персональную карточку (в памяти)
    bingo = generate_bingo_card()
    bingo_text = "\n".join([f"{i+1}. {cell}" for i, cell in enumerate(bingo)])

    # Кнопка для WebApp (пока заглушка)
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(
                text="🎯 Играть в чайное бинго",
                web_app=WebAppInfo(url="https://example.com/bingo")  # потом заменим на реальный WebApp
            )]
        ]
    )

    await message.answer(
        f"Привет, {username}! 🍵\nВот твоя карточка бинго:\n\n{bingo_text}\n\n"
        "Нажми кнопку ниже, чтобы открыть игру:",
        reply_markup=keyboard
    )

# ====== ЗАПУСК ======
async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
