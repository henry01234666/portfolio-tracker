import pytest
from decimal import Decimal
from portfolio import Trade, realized_pnl_avg_cost


def test_two_buys_then_partial_sell():
    trades = [
        Trade("AAPL", "buy", Decimal("100"), Decimal("10")),
        Trade("AAPL", "buy", Decimal("100"), Decimal("12")),
        Trade("AAPL", "sell", Decimal("150"), Decimal("15")),
    ]
    assert realized_pnl_avg_cost(trades) == Decimal("600")


def test_oversell_raises_error():
    trades = [
        Trade("AAPL", "buy", Decimal("100"), Decimal("10")),
        Trade("AAPL", "sell", Decimal("200"), Decimal("12")),
    ]
    with pytest.raises(ValueError):
        realized_pnl_avg_cost(trades)
        