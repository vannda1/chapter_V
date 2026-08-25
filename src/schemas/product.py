from decimal import Decimal
from pydantic import BaseModel,ConfigDict,Field

class ProductCreate(BaseModel):
    name:str=Field(max_length=128,min_length=3)
    description:str|None=None
    price:Decimal=Field(gt=0)
    stock_qty:int=Field(gt=0,default=0)
    is_available:bool=True

class ProductUpdate(BaseModel):
    name:str|None=Field(default=None,min_length=8,max_length=256)
    description:str|None=None
    price:Decimal|None=Field(gt=0,default=None)
    stock_qty:int|None=Field(default=None,ge=0)
    is_available:bool|None=None

class ProductResponse(BaseModel):
    id:int
    name:str
    description:str|None
    price:Decimal
    stock_qty:int
    is_available:bool
    model_config=ConfigDict(from_attributes=True)


