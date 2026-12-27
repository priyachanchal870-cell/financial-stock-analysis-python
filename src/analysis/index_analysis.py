
import numpy as np
import pandas as pd
class IndexAnalysis:
    def __init__(self, filter_data: pd.DataFrame):
        self.__data = filter_data

    def perform_analysis(self):
        print(f"Running Index Performance Analysis...")

        # Get start and end dates
        start_date = self.__data.index.min()
        end_date = self.__data.index.max()

        print(f"\nData Range: {start_date.date()} to {end_date.date()}")

        # Daily returns
        self.__data['Return'] = self.__data['Close'].pct_change()

        # Cumulative performance
        self.__data['Cumulative'] = (1 + self.__data['Return']).cumprod()

        # Annualized metrics (assuming 252 trading days)
        trading_days = 252
        annual_return = self.__data['Return'].mean() * trading_days
        annual_volatility = self.__data['Return'].std() * np.sqrt(trading_days)
        sharpe_ratio = annual_return / annual_volatility if annual_volatility != 0 else np.nan

        # Max drawdown
        cumulative_max = self.__data['Cumulative'].cummax()
        drawdown = (self.__data['Cumulative'] - cumulative_max) / cumulative_max
        max_drawdown = drawdown.min()

        # ---- Yearly Performance ----
        yearly = self.__data['Return'].groupby(self.__data.index.year).apply(lambda x: (1 + x).prod() - 1)

        # ---- Monthly Performance ----
        monthly = self.__data['Return'].groupby([self.__data.index.year, self.__data.index.month]).apply(
            lambda x: (1 + x).prod() - 1)

        # ---- Year-Month Table ----
        year_month = monthly.unstack(level=0)

        # Print results
        print(f"\nAnnualized Return     : {annual_return:.2%}")
        print(f"Annualized Volatility : {annual_volatility:.2%}")
        print(f"Sharpe Ratio          : {sharpe_ratio:.2f}")
        print(f"Max Drawdown          : {max_drawdown:.2%}")
        print(f"Final Cumulative Growth: {self.__data['Cumulative'].iloc[-1]:.2f}x")

        print("\nYearly Returns:")
        print(yearly.apply(lambda x: f"{x:.2%}"))

        print("\nMonthly Returns (Year, Month):")
        print(monthly.apply(lambda x: f"{x:.2%}"))

        print("\nYear-Month Table:")
        print(year_month.apply(lambda col: col.map(lambda x: f"{x:.2%}")))

        return {
            "annual_return": annual_return,
            "annual_volatility": annual_volatility,
            "sharpe_ratio": sharpe_ratio,
            "max_drawdown": max_drawdown,
            "final_cumulative": self.__data['Cumulative'].iloc[-1],
            "yearly": yearly,
            "monthly": monthly,
            "year_month": year_month
        }