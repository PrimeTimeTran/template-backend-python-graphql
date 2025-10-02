import asyncio
from src.graphql.foos.foo import Base
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from src.core.config import get_env
# from dotenv import load_dotenv
# load_dotenv(".env.local")

DB_HOST = get_env("host")
DB_PORT = get_env("port")
DB_NAME = get_env("dbname")
DB_USER = get_env("user")
DB_PASSWORD = get_env("password")

DATABASE_URL = (
    f"postgresql+asyncpg://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_async_engine(DATABASE_URL, echo=True, future=True)

AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    autocommit=False,
)


async def create_all_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("All tables created.")


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session


if __name__ == "__main__":
    asyncio.run(create_all_tables())
