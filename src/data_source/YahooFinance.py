import yfinance as yf
from config.symbol import START_DATE_OF_DATA

class YahooFinanceDataSource:

    def __init__(self, symbol : str):
        self.__symbol = symbol

    def fetch(self):
        ticker = yf.Ticker(ticker=self.__symbol)

        if START_DATE_OF_DATA:
            data = ticker.history(interval="1d", start=START_DATE_OF_DATA)
        else:
            data = ticker.history(interval="1d")
        return data