from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()
password=os.getenv("PASSWORD")
# PASS=os.environ("PASSWORD")
# PASS = os.environ["PASSWORD"]
# print(PASS)
DATABASE_URL = f"postgresql+asyncpg://postgres:{password}@localhost:5432/postgres"
print("Connecting to the database...", DATABASE_URL)
engine = create_async_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)

async def get_db():
    async with SessionLocal() as session:
        yield session