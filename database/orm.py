from database.connection import engine
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass

async def init_db():    #코루틴 객체를 만듦
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)