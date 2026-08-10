# src/orderbook.py

from typing import Dict, List, Optional
from decimal import Decimal
from .models import Order, Trade, Side

class OrderBook:
    def __init__(self):
        self.bids: Dict[Decimal, List[Order]] = {}
        self.asks: Dict[Decimal, List[Order]] = {}
        self.orders: Dict[str, Order] = {}
        self.trades: List[Trade] = []

    def add_order(self, order: Order) -> List[Trade]:
        self.orders[order.order_id] = order
        trades = self._match(order)
        if order.remaining_quantity > 0:
            book = self.bids if order.side == Side.BUY else self.asks
            if order.price in book:
                book[order.price].append(order)
            else:
                book[order.price] = [order]
        return trades

    def cancel_order(self, order_id: str) -> bool:

       # Find the order
       order = self.orders.get(order_id)
    
       if order is None:
           return False
    
       # Cancel the order (business logic lives in Order)
       order.cancel()
    
       # Select the correct side of the book
       book = self.bids if order.side == Side.BUY else self.asks
    
       # Remove the order from its price level if it is still present
       if order.price in book and order in book[order.price]:
           book[order.price].remove(order)
    
           # Remove the price level if no orders remain
           if len(book[order.price]) == 0:
               del book[order.price]
    
       return True

    def _match(self, incoming: Order) -> List[Trade]:
     trades: List[Trade] = []

     # Choose opposite book and traversal order
     if incoming.side == Side.BUY:
         book = self.asks
         prices = sorted(book.keys())
     else:
         book = self.bids
         prices = sorted(book.keys(), reverse=True)

     # Visit price levels
     for price in prices:

         # Stop if prices no longer cross
         if incoming.side == Side.BUY and price > incoming.price:
             break

         if incoming.side == Side.SELL and price < incoming.price:
             break

         # Match all orders at this price (FIFO)
         while price in book and book[price] and incoming.remaining_quantity > 0:

             resting = book[price][0]

             trade_qty = min(
                 incoming.remaining_quantity,
                 resting.remaining_quantity
             )

             # Determine buyer and seller IDs
             if incoming.side == Side.BUY:
                 buy_order_id = incoming.order_id
                 sell_order_id = resting.order_id
             else:
                 buy_order_id = resting.order_id
                 sell_order_id = incoming.order_id

             trade = Trade(
                 buy_order_id=buy_order_id,
                 sell_order_id=sell_order_id,
                 price=resting.price,
                 quantity=trade_qty,
             )

             trades.append(trade)
             self.trades.append(trade)

             incoming.fill(trade_qty)
             resting.fill(trade_qty)

             # Remove fully filled resting order
             if resting.remaining_quantity == 0:
                 book[price].pop(0)

             # Remove empty price level
             if price in book and len(book[price]) == 0:
                 del book[price]

             # Incoming order completely filled
             if incoming.remaining_quantity == 0:
                 return trades

     return trades

    @property
    def best_bid(self) -> Optional[Decimal]:
        return max(self.bids.keys()) if self.bids else None

    @property
    def best_ask(self) -> Optional[Decimal]:
        return min(self.asks.keys()) if self.asks else None

    @property
    def spread_bps(self) -> Optional[Decimal]:
        if self.best_bid and self.best_ask:
            mid = (self.best_bid + self.best_ask) / 2
            return ((self.best_ask - self.best_bid) / mid) * Decimal("10000")
        return None
