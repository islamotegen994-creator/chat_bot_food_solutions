import asyncio
import json
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import ReplyKeyboardBuilder
import database as db

# Конфигурация
TOKEN = "8665502560:AAF9WNAmne39MpbRdx2WVsClXs9sIdAho7s" 
logging.basicConfig(level=logging.INFO)

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Загрузка базы знаний
with open('kb_data.json', 'r', encoding='utf-8') as f:
    knowledge_base = json.load(f)

# Клавиатура
def main_kb():
    builder = ReplyKeyboardBuilder()
    builder.button(text="Касса")
    builder.button(text="Лента/Принтер")
    builder.button(text="Интернет")
    builder.button(text="Киоск")
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)

@dp.message(Command("start"))
async def start(message: types.Message):
    db.init_db()
    await message.answer(f"ИТ-Поддержка Food Solutions KZ рада приветствовать вас, {message.from_user.first_name}!\nВыберите категорию или опишите проблему.", reply_markup=main_kb())

@dp.message()
async def handle_help(message: types.Message):
    query = message.text.lower()
    user_id = message.from_user.id
    username = message.from_user.username
    
    # Логируем запрос в БД
    db.log_query(user_id, username, query)
    
    # Поиск ответа
    answer = "К сожалению, я не нашел точного решения. Попробуйте написать короче (напр. 'касса') или свяжитесь с инженером: @otegen_islam"
    
    for key, value in knowledge_base.items():
        if key in query:
            answer = value
            break
            
    await message.answer(answer)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())