async def iron_condor_live(broker,spot,qty):
    sell_ce=round((spot+200)/50)*50; buy_ce=sell_ce+200
    sell_pe=round((spot-200)/50)*50; buy_pe=sell_pe-200
    await broker.place_order(f"NSE_FO|NIFTY{sell_ce}CE","SELL",qty)
    await broker.place_order(f"NSE_FO|NIFTY{buy_ce}CE","BUY",qty)
    await broker.place_order(f"NSE_FO|NIFTY{sell_pe}PE","SELL",qty)
    await broker.place_order(f"NSE_FO|NIFTY{buy_pe}PE","BUY",qty)
