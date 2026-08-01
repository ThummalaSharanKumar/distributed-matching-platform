from dataclasses import dataclass, field
from enum import Enum
from decimal import Decimal
from datetime import datetime
import uuid

class Side(Enum):
    BUY = "BUY"
    SELL = "SELL"

class OrderStatus(Enum):
    NEW = "NEW"
    PARTIALLY_FILLED = "PARTIALLY_FILLED"
    FILLED = "FILLED"
    CANCELLED = "CANCELLED"

@dataclass
class Order:
    side: Side
    price: Decimal
    quantity: int

    order_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    remaining_quantity: int = None
    status: OrderStatus = OrderStatus.NEW
    created_at: datetime = field(default_factory=datetime.utcnow)

    def __post_init__(self):
        if self.remaining_quantity is None:
            self.remaining_quantity = self.quantity

    def fill(self, qty: int) -> None:
         if self.status == OrderStatus.CANCELLED:
            raise ValueError("Cannot fill a cancelled order")
         if qty <= 0:
             raise ValueError("Fill quantity must be greater than zero")

         if qty > self.remaining_quantity:
             raise ValueError("Fill quantity cannot exceed remaining quantity")

         self.remaining_quantity -= qty

         if self.remaining_quantity == 0:
             self.status = OrderStatus.FILLED
         else:
             self.status = OrderStatus.PARTIALLY_FILLED

    def cancel(self) -> bool:
         if self.status in (OrderStatus.FILLED, OrderStatus.CANCELLED):
             return False

         self.status = OrderStatus.CANCELLED
         return True

@dataclass
class Trade:
    buy_order_id: str
    sell_order_id: str
    price: Decimal
    quantity: int
    trade_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    executed_at: datetime = field(default_factory=datetime.utcnow)
    








