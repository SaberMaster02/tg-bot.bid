import random
import asyncio
import os
from aiogram import Bot, Dispatcher, F, types
from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.filters import CommandStart
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()

# Получаем токен из переменных окружения
API_TOKEN = os.getenv("BOT_TOKEN")

if not API_TOKEN:
    raise ValueError("Токен бота не найден! Проверьте файл .env")

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

answers = [
    '🔮 Бесспорно', '🔮 Предрешено', '🔮 Никаких сомнений', '🔮 Определённо да',
    '🔮 Можешь быть уверен в этом', '🔮 Мне кажется - да', '🔮 Вероятнее всего',
    '🔮 Хорошие перспективы', '🔮 Знаки говорят - да', '🔮 Да', '🚫 Даже не думай',
    '🚫 Мой ответ - нет', '🚫 По моим данным - нет', '🚫 Перспективы не очень хорошие',
    '⚠️ Весьма сомнительно', '🤔 Пока неясно, попробуй снова',
    '⏳ Спроси позже', '🙈 Лучше не рассказывать', '🌫 Сейчас нельзя предсказать',
    '🧘 Сконцентрируйся и спроси опять'
]


# --- Приветствие ---
@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    kb = InlineKeyboardBuilder()
    kb.add(
        InlineKeyboardButton(
            text="🔮 Сделать предсказание",
            callback_data="make_prediction"
        )
    )

    text = (
        "✨ *Приветствую тебя, путник!* ✨\n\n"
        "Говорит *Магический Шар* — древний хранитель шуточных пророчеств и тайных знаков.\n"
        "Я могу ответить на любой вопрос, где возможен ответ «да» или «нет».\n\n"
        "_Этот бот создан исключительно ради шутки, а любые совпадения — случайны!_\n\n"
        "Готов задать свой вопрос? 🔮"
    )

    await message.answer(text, reply_markup=kb.as_markup(), parse_mode="Markdown")


# --- Нажатие «Сделать предсказание» ---
@dp.callback_query(F.data == "make_prediction")
async def ask_question(callback: types.CallbackQuery):
    await callback.message.answer("🧙‍♂️ Задайте свой вопрос…")
    await callback.answer()


# --- Обработка вопроса ---
@dp.message(F.text)
async def answer_user(message: types.Message):
    # АНИМАЦИЯ ЗАГРУЗКИ
    loading_msg = await message.answer("🔮 Магический шар смотрит в будущее…")
    await asyncio.sleep(1.2)
    await loading_msg.edit_text("🔮 Магический шар вращается…")
    await asyncio.sleep(1.2)
    await loading_msg.edit_text("✨ Магический шар формирует предсказание…")
    await asyncio.sleep(1.2)

    # Случайный ответ
    prediction = random.choice(answers)

    await loading_msg.edit_text(f"🔔 *Предсказание готово!*\n\n{prediction}",
                                parse_mode="Markdown")

    # Кнопки "Да" / "Нет"
    kb = InlineKeyboardBuilder()
    kb.row(
        InlineKeyboardButton(text="🔮 Да, ещё предсказание", callback_data="make_prediction"),
        InlineKeyboardButton(text="❌ Нет, хватит", callback_data="stop")
    )

    await message.answer("Хочешь сделать ещё одно предсказание?",
                         reply_markup=kb.as_markup())


# --- Нажатие «Нет, хватит» ---
@dp.callback_query(F.data == "stop")
async def stop(callback: types.CallbackQuery):
    await callback.message.answer("✨ Магический шар скрывается в тумане… До новых встреч, путник!")
    await callback.answer()


# --- Запуск ---
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
