from decimal import Decimal
from src.models.Order import Order
from src.models.OrderItem import OrderItem
from src.repositories.order_repo import OrderRepository
from src.repositories.product_repo import ProductRepository
from src.repositories.user_repo import UserRepository
from src.schemas.order import OrderCreate

class OrderService:
    def __init__(self,order_repo: OrderRepository,user_repo: UserRepository,product_repo: ProductRepository,):
        self.order_repo = order_repo
        self.user_repo = user_repo
        self.product_repo = product_repo
    async def create_order(self,data: OrderCreate,):
# 1. Check user
        user = await self.user_repo.get_by_id(data.user_id)
        if not user:
            raise ValueError("User not found")
        total = Decimal("0.00")
        order = Order(user_id=data.user_id,status="pending",total_amount=Decimal("0.00"),)
        # 2. Process each product
        for item in data.items:
            product = await self.product_repo.get_by_ID(item.product_id)
            if not product:
                raise ValueError(f"Product {item.product_id} not found")
            if product.stock_qty < item.quantity:
                raise ValueError(f"Not enough stock for " ,f"{product.name}")
            unit_price = product.price
            item_total = (unit_price * item.quantity)
            total += item_total
            # 4. Reduce stock
            product.stock_qty -= (item.quantity)
            order_item = OrderItem( product_id=product.id, quantity=item.quantity,unit_price=unit_price,)
            order.items.append(order_item)
            order.total_amount = total
        return await self.order_repo.create(order)
    async def get_order(self,order_id: int,):
        return await self.order_repo.get_by_id(order_id)
    async def get_orders(self):
        return await self.order_repo.get_all()