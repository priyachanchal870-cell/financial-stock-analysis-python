import pandas as pd

class SaveData:

    def __init__(self):
        pass

    def save_to_local(self, path, data : pd.DataFrame):
        print(f"saving to local")

        data.to_csv(path, index=False)

        print(f"Saved to local : {path}")


