from pydantic import BaseModel,ConfigDict,EmailStr,Field

class UserCreate(BaseModel):
    name:str=Field(min_length=2,max_length=128)
    email:EmailStr

class UserUpdate(BaseModel):
    name:str|None=Field(default=None,min_length=2,max_length=128)
    email:EmailStr|None

class UserResponse(BaseModel):
    id:int
    name:str
    email:EmailStr
    model_config=ConfigDict(from_attributes=True)