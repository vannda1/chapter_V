from decimal import Decimal
from pydantic import ConfigDict,BaseModel,Field

class OrderItemCreate(BaseModel):
    product_id:int =Field(gt=0)
    quantity:int=Field(gt=0)
class OrderCreate(BaseModel):
    user_id:int=Field(gt=0)
    items:list[OrderItemCreate]=Field(min_length=1)

class OrderStatusUpdate(BaseModel):
    status:str

class OrderItemsResponse(BaseModel):
    id:int
    product_id:int
    quantity:int
    unit_price:Decimal
    model_config=ConfigDict(from_attributes=True)

class OrderResponse(BaseModel):
    id:int 
    user_id:int
    status:str
    total_amount:Decimal
    items:list[OrderItemsResponse]
    model_config=ConfigDict(from_attributes=True)