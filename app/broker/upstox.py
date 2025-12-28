import aiohttp
from datetime import datetime
from app.database.db import SessionLocal
from app.database.models import UpstoxToken
class UpstoxBroker:
    def __init__(self): self.base="https://api.upstox.com/v2"; self.load_token()
    def load_token(self):
        db=SessionLocal(); t=db.query(UpstoxToken).first()
        if not t or t.expires_at<datetime.utcnow(): raise Exception("Upstox token expired")
        self.headers={"Authorization":f"Bearer {t.access_token}","Accept":"application/json","Content-Type":"application/json"}
    async def place_order(self,inst,side,qty):
        async with aiohttp.ClientSession() as s:
            async with s.post(f"{self.base}/order/place",json={"instrument_token":inst,"quantity":qty,"transaction_type":side,"order_type":"MARKET","product":"I","validity":"DAY"},headers=self.headers) as r: return await r.json()
    async def get_pnl(self):
        async with aiohttp.ClientSession() as s:
            async with s.get(f"{self.base}/portfolio/positions",headers=self.headers) as r:
                d=await r.json(); return sum(p.get("pnl",0) for p in d.get("data",[]))
