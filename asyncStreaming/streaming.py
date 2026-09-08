#!/usr/bin/env python

"""Client using the asyncio API."""

import asyncio
from websockets.asyncio.client import connect


async def hello():
    async with connect("ws://localhost:8765") as websocket:
        await websocket.send("Hello world!")
        uri = "wss://ws.kraken.com/v2"
    with connect(uri) as websocket:
        name = {
    "method": "subscribe",
    "params": {
        "channel": "ticker",
        "symbol": [
            "ALGO/USD"
        ]
    }
}       
        dict_bytes = json.dumps(name).encode('utf-8')


        websocket.send(dict_bytes)
        print(f"sent request")

        while True:
            greeting = websocket.recv()
            print(f"<<< {greeting}")


if __name__ == "__main__":
    asyncio.run(hello())