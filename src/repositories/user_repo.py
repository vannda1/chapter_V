from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.User import User

class UserRepository:
    def __init__(self,db:AsyncSession) -> None:
        self.db=db
    async def create(self,name:str,email:str):
        user=User(name=name,email=email)
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user
    async def get_by_id(self,user_id:int):
        return await self.db.get(User,user_id)
    
    async def get_by_email(self,email:str):
        # return await self.db.get(User,email)
        result=await self.db.execute(select(User).where(User.email==email))
        return result.scalar_one_or_none()
    async def get_all(self):
        result= await self.db.execute(select(User))
        return result.scalars().all()
    async def delete(self,user:User):
        await self.db.delete(user)
        await self.db.commit()

     