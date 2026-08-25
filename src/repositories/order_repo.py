from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from src.models.Order import Order

class OrderRepository:
    def __init__(self,db:AsyncSession) -> None:
        self.db=db
    async def create(self,order:Order):
        self.db.add(order)
        await self.db.commit()
        await self.db.refresh(order)
        return order
    async def get_by_id(self,order_id:int):
        result=await self.db.execute(select(Order).options(selectinload(Order.items)).where(Order.id==order_id))
        return result.scalar_one_or_none()
    async def get_all(self):
        result= await self.db.execute(select(Order).options(selectinload(Order.items)))
        return result.scalars().all()
    async def save(self):
        await self.db.commit()