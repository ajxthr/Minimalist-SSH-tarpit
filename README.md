# Minimalist Python SSH Tarpit

A lightweight, SSH tarpit written in 15 lines of code using Python's `asyncio`. It traps automated SSH brute-force bots in an infinite loop.

## How It Works

According to **RFC 4253 (Section 4.2)**, an SSH server is allowed to send any lines of text *before* sending its identification string. Clients must keep reading until they see a line starting with `SSH-`.

This tarpit exploits that rule as it accepts incoming TCP connections, Sends a random 4-digit number every 10 seconds and never sends the identification banner.
Automated scanners and brute-force bots stay stuck waiting for a handshake that never arrives.
It catches any exceptions when the bot disconnects (program terminates).
Note: By default it listens on port 2222

## Why `asyncio`?
Python's `asyncio` event loop allows a single thread to juggle thousands of trapped bots concurrently without the overhead of spawning a separate OS thread per connection.

## Usage - (Requires Python 3.7+):
```bash 
python3 tarpit.py
```
License
This project is licensed under the MIT License — see the LICENSE file for details.
