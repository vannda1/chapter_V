from decimal import Decimal
from sqlalchemy import String, Numeric, ForeignKey
from sqlalchemy.orm import mapped_column,Mapped,relationship
from src.models.base import Base

class Order(Base):
    __tablename__="orders"


    id:Mapped[int]=mapped_column(primary_key=True)
    user_id:Mapped[int]=mapped_column(ForeignKey("users.id"),nullable=False)
    status:Mapped[str]=mapped_column(String(32),default="Pending",nullable=False)
    total_amount:Mapped[Decimal]=mapped_column(Numeric(10,2),default=0,nullable=False)

    user=relationship("User",back_populates="orders")
    items = relationship(
      "OrderItem", back_populates="order", cascade="all, delete-orphan"
  )
