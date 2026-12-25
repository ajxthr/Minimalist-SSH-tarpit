import asyncio, random


async def trap(reader, writer):
    try:
        while True:
            await asyncio.sleep(10)
            writer.write(f"{random.randint(1000, 9999)}\r\n".encode())
            await writer.drain()
    except Exception:
        pass
    finally:
        writer.close()


async def main():
    server = await asyncio.start_server(trap, "0.0.0.0", 2222)
    async with server:
        await server.serve_forever()


asyncio.run(main())