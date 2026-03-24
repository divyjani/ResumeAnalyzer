import asyncpg
import asyncio

async def test():
    conn = await asyncpg.connect(
        user='postgres',
        password='dIvy@1234',
        database='postgres',
        host='localhost',
        port=5432
    )
    
    print("Connected successfully!",conn)
    await conn.close()

asyncio.run(test())