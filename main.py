import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from config import API_TOKEN
from handlers import start, appeals, admins
from database.db import init_db

async def main():
    logging.basicConfig(level=logging.INFO)
    
    bot = Bot(token=API_TOKEN)
    dp = Dispatcher(storage=MemoryStorage())
    
    init_db()
    
    dp.include_router(start.router)
    dp.include_router(appeals.router)
    dp.include_router(admins.router)
    
    await dp.start_polling(bot)
    
if __name__ == "__main__":
    asyncio.run(main())