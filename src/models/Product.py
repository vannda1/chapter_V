from decimal import Decimal
from sqlalchemy import String,Boolean,Numeric,Text
from sqlalchemy.orm import Mapped,mapped_column,relationship
from src.models.base import Base

class Product(Base):
    __tablename__="products"
    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(128),nullable=False,index=True)
    description:Mapped[str|None]=mapped_column(String(256),nullable=True)
    price:Mapped[Decimal]=mapped_column(Numeric(10,2),default=0,nullable=False)
    stock_qty:Mapped[int]=mapped_column(default=0,nullable=False)
    is_available:Mapped[bool]=mapped_column(Boolean,default=True,nullable=False)
    #order_items=relationship("Order",back_populates="product")
    order_items = relationship("OrderItem", back_populates="product")
