
from config.portfolio import INITIAL_CAPITAL, PORTFOLIO
from src.portfolio.portfolio_builder import PortfolioBuilder


builder = PortfolioBuilder(
    initial_capital=INITIAL_CAPITAL,
    allocations=PORTFOLIO
)

result = builder.get_portfolio_summary()

print("\nPORTFOLIO SUMMARY")
print("----------------------------")

print("Initial Capital:", result["initial_capital"])
print("Total Allocated:", result["total_allocated"])
print("Remaining Cash:", result["remaining_capital"])

print("\nSTOCK ALLOCATION")

for stock in result["stocks"]:
    print(
        stock["symbol"],
        "| Allocation:", stock["allocation"],
        "| Weight:", str(stock["weight"]) + "%"
    )
