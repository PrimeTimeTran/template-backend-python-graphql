# tests/conftest.py
import pytest
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os


@pytest.fixture(scope="session", autouse=True)
def load_test_env():
    load_dotenv(".env.testing")


@pytest.fixture
async def test_db():
    engine = create_async_engine(os.getenv("DATABASE_URL"), echo=True)
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    async with engine.begin() as conn:
        # Drop and recreate all tables before each test
        from src.graphql.foos.foo import Base

        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    async with async_session() as session:
        yield session
