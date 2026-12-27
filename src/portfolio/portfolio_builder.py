import math

class PortfolioBuilder:

    def __init__(self, initial_capital, allocations):

        self.initial_capital = initial_capital
        self.allocations = allocations

        self.validate_portfolio()

    def validate_portfolio(self):

        if (
            isinstance(self.initial_capital, bool)
            or not isinstance(self.initial_capital, (int, float))
            or not math.isfinite(self.initial_capital)
            or self.initial_capital <= 0
        ):
            raise ValueError("Initial capital must be a positive number")

        if not isinstance(self.allocations, dict) or not self.allocations:
            raise ValueError("Portfolio must contain at least one stock")

        for symbol, amount in self.allocations.items():

            if not isinstance(symbol, str) or not symbol.strip():
                raise ValueError("Invalid stock symbol")

            if (
                isinstance(amount, bool)
                or not isinstance(amount, (int, float))
                or not math.isfinite(amount)
                or amount <= 0
            ):
                raise ValueError(
                    f"Invalid allocation for {symbol}"
                )

        total_allocated = sum(self.allocations.values())

        if total_allocated > self.initial_capital:
            raise ValueError(
                "Total allocation exceeds available capital"
            )

    def get_portfolio_summary(self):

        total_allocated = sum(self.allocations.values())

        remaining_capital = (
            self.initial_capital - total_allocated
        )

        portfolio = []

        for symbol, amount in self.allocations.items():

            weight = (amount / self.initial_capital) * 100

            portfolio.append({
                "symbol": symbol,
                "allocation": amount,
                "weight": round(weight, 2)
            })

        return {
            "initial_capital": self.initial_capital,
            "total_allocated": total_allocated,
            "remaining_capital": remaining_capital,
            "stocks": portfolio
        }


