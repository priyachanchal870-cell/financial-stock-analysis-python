from src.data_source.YahooFinance import YahooFinanceDataSource
from src.save_data.savedata import SaveData
from src.analysis.filtering import FilteringData
from config.symbol import SYMBOLS, RUN_ON_SEGMENT
from pathlib import Path
from src.analysis.stock_analysis import StockAnalysis
from src.analysis.index_analysis import IndexAnalysis
from config.segment import INDEX, STOCK
import pandas as pd



class ProjectEngine:

    PROJECT_ROOT = Path(__file__).resolve().parents[2]
    DATA_DIR = PROJECT_ROOT / "data"

    def __init__(self):
        self.DATA_DIR.mkdir(parents=True, exist_ok=True)


    def run(self, debug = False):
        print(f"Application Engine started...")
        for stock in SYMBOLS:
            print(f"Processing for :{stock}")

            setup_data = YahooFinanceDataSource(stock)
            ydata = setup_data.fetch()

            save_data = SaveData()
            path = self.DATA_DIR / f"{stock}.csv"
            save_data.save_to_local(path, ydata)


            #Apply clenaing, vlaidation ,
            filter_df = FilteringData(ydata)
            ydata = filter_df.cleaning(debug)
            ydata = filter_df.validation(debug)

            # Running Performance Analysis
            if RUN_ON_SEGMENT[0] == INDEX:
                analysis = IndexAnalysis(ydata)
                analysis.perform_analysis()

            elif  RUN_ON_SEGMENT[0] == STOCK:
                analysis = StockAnalysis(ydata)
                analysis.perform_analysis()
            else:
                print(f"No segments selected.....")



            if debug:
                print(f"Columns are: {list(ydata.columns)}")
                print(ydata.head())


            print(f"Length of Record {len(ydata)}")

