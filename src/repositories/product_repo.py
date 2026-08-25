from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.Product import Product

class ProductRepository:
    def __init__(self,db:AsyncSession) -> None:
       self.db=db
    async def create(self,**data):
        product=Product(**data)
        self.db.add(product)
        await self.db.commit()
        await self.db.refresh(product)
        return product
    async def get_by_ID(self,product_id:int):
        return await self.db.get(Product,product_id)
    async def get_all(self,skip:int,limit:int):
        result= await self.db.execute(select(Product).offset(skip).limit(limit))
        return  result.scalars().all()

    
    async def update(self,product:Product,**data):
        for key,value in data.items():
            setattr(product,key,value)
        await self.db.commit()
        await self.db.refresh(product)
        return product
    async def delete(self,product:Product):
        await self.db.delete(product)
        await self.db.commit()
       