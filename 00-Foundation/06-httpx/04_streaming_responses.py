"""
Topic: Streaming Responses
--------------------------
Normally httpx downloads the WHOLE body before you can use it. Streaming lets you read it
piece by piece as it arrives: needed for big files and for LLM "token streaming".

    with client.stream("GET", url) as r:
        for line in r.iter_lines():    # text, line by line
        for chunk in r.iter_bytes():   # raw bytes, chunk by chunk
        for text in r.iter_text():     # decoded text chunks

How LLM streaming works: the API answers with Server-Sent Events (SSE), a text stream like
    data: {"type": "content_block_delta", "delta": {"text": "Hel"}}
    data: {"type": "content_block_delta", "delta": {"text": "lo"}}
Your code reads it with iter_lines(), parses each "data:" line and prints the text as it comes.
(SDKs like anthropic do exactly this using httpx.)
"""

import json
import sys
import time

import httpx

try:
    with httpx.Client(timeout=15) as client:
        # 1. iter_lines: httpbin /stream/3 sends 3 JSON lines
        with client.stream("GET", "https://httpbin.org/stream/3") as r:
            print("1. status:", r.status_code)              # 1. status: 200
            for line in r.iter_lines():
                print("   got id", json.loads(line)["id"])
        #    got id 0
        #    got id 1
        #    got id 2

        # 2. iter_bytes: /drip sends 5 bytes slowly over 2 seconds, one at a time
        start = time.perf_counter()
        with client.stream("GET", "https://httpbin.org/drip",
                           params={"numbytes": 5, "duration": 2, "delay": 0}) as r:
            for chunk in r.iter_bytes():
                print(f"2. {len(chunk)} byte(s) at {time.perf_counter() - start:.1f}s")
        # e.g.
        # 2. 1 byte(s) at 0.6s
        # 2. 1 byte(s) at 1.0s
        # ...   (data arrives gradually, we don't wait for all of it)

        # 3. Big download in chunks: memory stays small, track progress
        total = 0
        with client.stream("GET", "https://httpbin.org/bytes/50000") as r:
            for chunk in r.iter_bytes(chunk_size=10_000):
                total += len(chunk)
        print("3. downloaded", total, "bytes")              # 3. downloaded 50000 bytes

except (httpx.ConnectError, httpx.TimeoutException) as e:
    sys.exit(f"Network problem ({type(e).__name__}). Check your internet connection and try again.")


# 4. Parsing an SSE stream (simulated LLM output, works offline)
fake_sse = """event: message_start
data: {"type": "message_start"}

data: {"type": "content_block_delta", "delta": {"text": "Stream"}}

data: {"type": "content_block_delta", "delta": {"text": "ing "}}

data: {"type": "content_block_delta", "delta": {"text": "works!"}}

data: {"type": "message_stop"}
"""


def read_sse(lines):
    for line in lines:
        if line.startswith("data: "):
            event = json.loads(line[len("data: "):])
            if event["type"] == "content_block_delta":
                yield event["delta"]["text"]


print("4. ", end="")
for token in read_sse(fake_sse.splitlines()):
    print(token, end="", flush=True)                        # printed piece by piece
print()                                                     # 4. Streaming works!
# With a real API:  with client.stream("POST", url, json=payload) as r: read_sse(r.iter_lines())
