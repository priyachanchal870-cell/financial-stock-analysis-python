#Cleaning

class FilteringData:

    def __init__(self, data):
        print("Filtering Data ..")
        self.__data = data

    def cleaning(self, debug = False):
        print(f"Cleaning data...")

        if debug:
            print(f"Before Cleaning : {self.__data.columns}")

        #remove columns
        if  "Dividends" in self.__data.columns:
            del self.__data['Dividends']

        if  "Stock Splits" in self.__data.columns:
            del self.__data['Stock Splits']

        if debug:
            print(f"After Cleaning : {self.__data.columns}")

        #remove records which is null
        #Remove every row that has any null value
        if debug:
            print(f"Before Removing null : {len(self.__data)}")
        missing_before = int(self.__data.isna().sum().sum())
        df = self.__data.dropna(how="any")

        if debug:
            print(f"After Removing null : {len(self.__data)}")

        return df

    def validation(self, debug=False):
        # OPEN HIGH LOW CLOSE

        if debug:
            print(f"Before Validation : {self.__data.columns}")

        for idx, row in self.__data.iterrows():
            open = row['Open']
            high = row['High']
            low = row['Low']
            close = row['Close']

            # Case 1: High must be the maximum
            if high < max(open, close, low):
                print(f"Data Error at index {idx}: High is not the maximum")

            # Case 2: Low must be the minimum
            if low > min(open, close, high):
                print(f"Data Error at index {idx}: Low is not the minimum")

            # Case 3:(RANGE) Open must lie between High and Low
            if not (low <= open <= high):
                print(f"Data Error at index {idx}: Open not between High and Low")

            # Case 4: Close must lie between High and Low
            if not (low <= close <= high):
                print(f"Data Error at index {idx}: Close not between High and Low")


        return self.__data