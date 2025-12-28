import asyncio
from app.bot.order_flow import order_flow_signal
from app.bot.option_selling import iron_condor_live
from app.broker.upstox import UpstoxBroker
from app.bot.pnl_guard import pnl_guard
class TradingBot:
    def __init__(self): self.running=True; self.broker=UpstoxBroker()
    async def start(self):
        while self.running:
            await pnl_guard(self.broker)
            if order_flow_signal()=="SIDEWAYS": await iron_condor_live(self.broker,22500,50)
            await asyncio.sleep(30)
    async def stop(self): self.running=False
