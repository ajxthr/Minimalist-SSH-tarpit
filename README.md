# Minimalist Python SSH Tarpit

A lightweight, SSH tarpit written in ~15 lines of Python using `asyncio`. It traps automated SSH brute-force bots in an infinite handshake loop while using minimal CPU and memory.

## How It Works

According to **RFC 4253 (Section 4.2)**, an SSH server is allowed to send arbitrary lines of text *before* sending its `SSH-2.0-...` identification string. Clients must keep reading until they see a line starting with `SSH-`.

This tarpit exploits that rule by:
1. Accepting incoming TCP connections.
2. Sending a random 4-digit number followed by `\r\n` every 10 seconds.
3. Never sending an `SSH-2.0-` banner.

Because digits can never start with `SSH-`, automated scanners and brute-force bots stay stuck waiting for a handshake that never arrives.

## Why `asyncio`?

Python's `asyncio` event loop allows a single thread to juggle thousands of trapped bots concurrently without the overhead of spawning a separate OS thread per connection.


## Usage - (Requires Python 3.7+):
```bash 
python3 tarpit.py

