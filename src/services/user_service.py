from src.repositories.user_repo import UserRepository
from src.schemas.user import UserCreate
class UserService:
    def __init__(self,repo:UserRepository) -> None:
        self.repo=repo
    async def create_user(self,data:UserCreate):
        existing_user=await self.repo.get_by_email(data.email)
        if(existing_user):
            raise ValueError("Email already exist")
        return await self.repo.create(name=data.name,email=data.email)
    async def get_users(self):
        return await self.repo.get_all()
    async def get_user(self,user_id:int):
        return await self.repo.get_by_id(user_id);