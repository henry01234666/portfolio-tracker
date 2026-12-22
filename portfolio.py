from dataclasses import dataclass
from decimal import Decimal

@dataclass
class Trade:
    symbol: str
    side: str  # "buy" 或 "sell"
    qty: Decimal
    price: Decimal
    fee: Decimal = Decimal("0")

def realized_pnl_avg_cost(trades):
    positions = {}
    total_pnl = Decimal("0")

    for t in trades:
        qty, avg_cost  = positions.get(t.symbol, (Decimal("0"), Decimal("0")))

        if t.side == "buy":
            new_qty = qty + t.qty
            avg_cost = (qty*avg_cost+t.qty*t.price)/new_qty
            qty = new_qty
        elif t.side == "sell":
            if t.qty > qty:
                raise ValueError(f"Cannot sell {t.qty} {t.symbol}: only hold {qty}") 
            total_pnl += t.qty *(t.price - avg_cost)
            qty -= t.qty
            if qty == 0:
                avg_cost = Decimal("0")
        else:
            raise ValueError(f"Unknown side: {t.side}")
        positions[t.symbol] = (qty, avg_cost)
    return total_pnl