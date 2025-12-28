async def pnl_guard(broker):
    pnl=await broker.get_pnl()
    if pnl<-3000: raise Exception("Daily loss limit hit")
