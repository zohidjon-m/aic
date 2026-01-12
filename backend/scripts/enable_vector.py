import asyncio
from app.db.session import engine
from sqlalchemy import text

async def enable_vector():
    async with engine.begin() as conn:
        await conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    print("Vector extension enabled.")

if __name__ == "__main__":
    asyncio.run(enable_vector())
