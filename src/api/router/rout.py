from fastapi import (APIRouter,Depends,HTTPException, Query,status)
from sqlalchemy.ext.asyncio import AsyncSession
from src.api.dependencies import get_db
from src.repositories.user_repo import UserRepository
from src.schemas.user import(UserCreate,UserResponse)
from src.services.user_service import UserService


routers=[]

user=APIRouter(prefix="/users",tags=['Users'])
def get_user_service(db:AsyncSession=Depends(get_db))->UserService:
    repo=UserRepository(db)
    return UserService(repo)
@user.post("/",response_model=UserResponse,status_code=status.HTTP_201_CREATED)
async def create_user(data:UserCreate,service:UserService=Depends(get_user_service)):
    try:
        return await service.create_user(data)
    except ValueError as ex:
        raise HTTPException(status_code=409,detail=str(ex))
@user.get("/",response_model=list[UserResponse])
async def get_users(service:UserService=Depends(get_user_service)):
    return await service.get_users()
@user.get("/{user_id}",response_model=UserResponse)
async def get_user(user_id:int,service:UserService=Depends(get_user_service)):
    user= await service.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404,detail="user not found")
    return user

routers.append(user)

from src.repositories.product_repo import ProductRepository
from src.schemas.product import(ProductCreate,ProductResponse,ProductUpdate)
from src.services.product_service import ProductService




product=APIRouter(prefix="/products",tags=["Products"])

async def get_products_service(db:AsyncSession=Depends(get_db)):
    repo=ProductRepository(db)
    return ProductService(repo)
@product.post("/",response_model=ProductResponse,status_code=status.HTTP_201_CREATED)
async def create_product(data:ProductCreate,service:ProductService=Depends(get_products_service)):
    return await service.create_product(data)

@product.get("/",response_model=list[ProductResponse],)
async def get_products(page:int=Query(defaul=1,ge=1,),limit:int=Query(default=10,ge=1,le=100),
                      service:ProductService=Depends(get_products_service),):
    skip= (page - 1) * limit
    return await service.get_products(skip=skip,limit=limit,)
    #return await service.get_products()

@product.get("/{product_id}",response_model=ProductResponse)
async def get_product(product_id:int,service:ProductService=Depends(get_products_service)):
    product=await service.get_product(product_id=product_id)
    if not product:
        raise HTTPException(status_code=404,detail="product not found")
    return product
@product.patch("/product_id",response_model=ProductResponse)
async def product_update(product_id:int,data:ProductUpdate,service:ProductService=Depends(get_products_service)):
    product=await service.get_update(product_id,data)
    if not product:
        raise HTTPException(status_code=404,detail="not found")
@product.delete("/product_id")
async def delete_product(product_id:int,service:ProductService=Depends(get_products_service)):
    delete=await service.delete_product(product_id)
    if not delete:
        raise HTTPException(status_code=404,detail="not found")
    return {"message":"Product delete successfully "}
routers.append(product)





from src.services.order_service import OrderService
from src.repositories.order_repo import OrderRepository
from src.schemas.order import(OrderResponse,OrderCreate)
order=APIRouter(prefix="/orders",tags=["Orders"])
def get_order_service(db:AsyncSession=Depends(get_db)):
    return OrderService(order_repo=OrderRepository(db),user_repo=UserRepository(db),product_repo=ProductRepository(db))


@order.post("/",response_model=OrderResponse,status_code=status.HTTP_201_CREATED)
async def create_order(data:OrderCreate,service:OrderService=Depends(get_order_service)):
    try:
        return await service.create_order(data)
    except ValueError as ex:
        raise HTTPException(status_code=400,detail=str(ex))


    
@order.get("/",response_model=list[OrderResponse])
async def get_orders(service:OrderService=Depends(get_order_service)):
    return await service.get_orders()

@order.get("/{order_id}",response_model=OrderResponse)
async def get_order(order_id:int,service:OrderService=Depends(get_order_service)):
    order=await service.get_order(order_id)
    if not order:
        raise HTTPException(status_code=400,detail="not found")
    return order



routers.append(order)




