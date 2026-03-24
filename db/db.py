from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
import os

password=os.getenv("password")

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