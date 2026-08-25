from src.repositories.product_repo import ProductRepository
from src.schemas.product import (ProductCreate,ProductUpdate)

class ProductService:
    def __init__(self,repo:ProductRepository) -> None:
        self.repo=repo
    async def create_product(self,data:ProductCreate):
        return await self.repo.create(**data.model_dump())
    async def get_product(self,product_id:int):
        return await self.repo.get_by_ID(product_id=product_id)
    async def get_products(self,skip:int=0,limit:int=10):
        return await self.repo.get_all(skip=skip,limit=limit)


    
    async def get_update(self,product_id:int,data:ProductUpdate):
        pro= await self.get_product(product_id=product_id)
        if not pro:
            return None
        update_data=data.model_dump(exclude_unset=True)
        return await self.repo.update(pro,**update_data)
    async def delete_product(self,product_id:int):
        product=await self.get_product(product_id=product_id)
        if not product:
            return False
        await self.repo.delete(product=product)
        return True
