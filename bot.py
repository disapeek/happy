import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
import google.generativeai as genai

TELEGRAM_TOKEN = "8766156949:AAHGX7Nhzf96LEVYbnRkWB5dBkqVeDRf66k"
GEMINI_API_KEY = "AIzaSyB-JpXC8CJRf5jkxXASz0K1PjWQjkPVDP4"

genai.configure(api_key=GEMINI_API_KEY)

def get_available_model():
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            return m.name
    return "gemini-pro" 

selected_model_name = get_available_model()
print(f"Использую модель: {selected_model_name}")
model = genai.GenerativeModel(selected_model_name)

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer("Привіт! Це розважальний чат бот!")

@dp.message()
async def chat_with_ai(message: types.Message):
    await bot.send_chat_action(message.chat.id, action="typing")
    
    try:
        response = model.generate_content(message.text)
        
        await message.answer(response.text)
    except Exception as e:
        logging.error(f"Ошибка: {e}")
        await message.answer("Упс, что-то пошло не так при общении с ИИ.")

async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())