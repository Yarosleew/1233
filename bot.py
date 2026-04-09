'''# Імпортуємо бібліотеки
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart

# Сюди вставляємо свій токен з BotFather
API_TOKEN = "import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart, Command

# Встав сюди свій токен
bot = Bot(token="8742759318:AAFPb8YA4nosD5GsXcsjZGvo76SvY6b9ZHc")
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Привіт! Напиши /joke, щоб почути жарт.")

@dp.message(Command("joke"))
async def joke(message: Message):
    await message.answer("Чому програмісти не люблять природу? Бо там забагато багів. 💻")

@dp.message(Command("help"))
async def help_cmd(message: Message):
    await message.answer("Команди: /start, /joke") '''
