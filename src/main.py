from fastapi import FastAPI
from src.api.router.orders import router as users_router
#from src.api.router.products import router as products_router
from src.api.router.users import router as orders_router
from src.api.router.rout import routers
from contextlib import asynccontextmanager
from src.core.database import create_db_tables

@asynccontextmanager
async def lifespan(app:FastAPI):
    print("start programe")
    await create_db_tables()
    print("database ready")
    yield 
    print("app shutdown")
def create_app()->FastAPI:
    app=FastAPI(title='E-Commerce API',version="1.0.0",lifespan=lifespan,)
    for rout in routers:
        app.include_router(rout)
    return app

app = create_app()
# app.include_router(users_router)
# app.include_router(products_router)
# app.include_router(orders_router)


@app.get("/")
async def root():
    return {"message":"Home"}
