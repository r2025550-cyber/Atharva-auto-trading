import asyncio
from fastapi import FastAPI
from contextlib import asynccontextmanager
from dotenv import load_dotenv
from app.bot.trading_bot import TradingBot
from app.database.init_db import init_db
load_dotenv()
bot=None
@asynccontextmanager
async def lifespan(app: FastAPI):
    global bot
    init_db()
    bot=TradingBot()
    asyncio.create_task(bot.start())
    yield
    await bot.stop()
app=FastAPI(lifespan=lifespan)
@app.get("/")
def health(): return {"status":"running"}
