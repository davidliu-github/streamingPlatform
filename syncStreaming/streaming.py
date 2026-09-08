#!/usr/bin/env python

from websockets.sync.client import connect
import json

def hello():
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
    hello()

    