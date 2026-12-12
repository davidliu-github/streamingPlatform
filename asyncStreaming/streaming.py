#!/usr/bin/env python

"""Client using the asyncio API."""

import asyncio
import json
from websockets.asyncio.client import connect


async def main():
    symbols = ["ALGO/USD"]
    async with asyncio.TaskGroup() as tg:
        for i in symbols:
            tg.create_task(stream(i))

## "ALGO/USD"
async def stream(symbol):
    uri = "wss://ws.kraken.com/v2"
    async with connect(uri) as websocket:
        name = {
            "method": "subscribe",
            "params": {"channel": "ticker", "symbol": [symbol]},
        }

        await websocket.send(json.dumps(name))
        print(f"Sent request for {symbol} \n")

        subscribe = await websocket.recv()
        print(f"Subscription message received for {symbol} \n")
        print(subscribe + "\n")

        while True:
            status = await websocket.recv()
            print(status)


if __name__ == "__main__":
    asyncio.run(main())
