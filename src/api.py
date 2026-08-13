from decimal import Decimal
from enum import Enum

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from .models import Order, Side
from .orderbook import OrderBook

app = FastAPI(title="Order Book Engine")

# Single in-memory order book
book = OrderBook()

class SideEnum(str, Enum):
    BUY = "BUY"
    SELL = "SELL"


class NewOrderRequest(BaseModel):
    side: SideEnum
    price: Decimal
    quantity: int

@app.post("/orders")
async def submit_order(request: NewOrderRequest):

    # Convert API enum to domain enum
    domain_side = Side(request.side.value)

    # Create domain object
    order = Order(
        side=domain_side,
        price=request.price,
        quantity=request.quantity,
    )

    # Send it to the matching engine
    trades = book.add_order(order)

    # Return API response
    return {
        "order_id": order.order_id,
        "status": order.status.value,
        "remaining_quantity": order.remaining_quantity,
        "trades_generated": len(trades),
    }

@app.delete("/orders/{order_id}")
async def cancel_order(order_id: str):

    success = book.cancel_order(order_id)

    if not success:
        raise HTTPException(
            status_code=404,
            detail="Order not found",
        )

    return {
        "message": "Order cancelled successfully"
    }

@app.get("/orderbook")
async def get_orderbook():

    return {
        "best_bid": str(book.best_bid) if book.best_bid is not None else None,
        "best_ask": str(book.best_ask) if book.best_ask is not None else None,
        "spread_bps": str(book.spread_bps) if book.spread_bps is not None else None,
    }

@app.get("/health")
async def health():
    return {"status": "ok"}