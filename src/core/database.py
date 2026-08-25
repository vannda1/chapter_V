from collections.abc import AsyncGenerator
from sqlalchemy.ext.asyncio import( AsyncSession,async_sessionmaker,create_async_engine)
from src.core.config import settings
from src.models.base import Base


engine= create_async_engine(settings.database_url,echo=True,)

AsyncSessionLocal=async_sessionmaker(bind=engine,class_=AsyncSession,expire_on_commit=False)

async def get_db()-> AsyncGenerator[AsyncSession,None]:
    async with AsyncSessionLocal() as session:
        yield session
async def create_db_tables():
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
