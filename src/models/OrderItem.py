from decimal import Decimal
from sqlalchemy import ForeignKey,Numeric
from sqlalchemy.orm import Mapped,mapped_column,relationship
from src.models.base import Base
class OrderItem(Base):
    __tablename__="order_items"
    id:Mapped[int]=mapped_column(primary_key=True)
    
    quantity:Mapped[int]=mapped_column(nullable=False,default=0)
    unit_price:Mapped[Decimal]=mapped_column(Numeric(10,2),nullable=False,default=0)

    #foreignkey 
    order_id:Mapped[int]=mapped_column(ForeignKey("orders.id"),nullable=False)
    product_id:Mapped[int]=mapped_column(ForeignKey("products.id"),nullable=False)

    #back relationships
    order=relationship("Order",back_populates="items")
    product=relationship("Product",back_populates="order_items")