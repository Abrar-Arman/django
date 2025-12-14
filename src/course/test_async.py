import asyncio
import time
import httpx

URL = "http://127.0.0.1:8000/async-test/"

async def send(client):
    await client.get(URL)

async def main():
    start = time.time()
    async with httpx.AsyncClient() as client:  # ONE client for all
        tasks = [asyncio.create_task(send(client)) for _ in range(20)]
        await asyncio.gather(*tasks)
    print("Total time:", time.time() - start)

asyncio.run(main())

