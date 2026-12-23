from pathlib import Path
import pandas as pd


class Olist:
    """
    The Olist class provides methods to interact with Olist's e-commerce data.

    Methods:
        get_data():
            Loads and returns a dictionary where keys are dataset names (e.g., 'sellers', 'orders')
            and values are pandas DataFrames loaded from corresponding CSV files.

        ping():
            Prints "pong" to confirm the method is callable.
    """
    def get_data(self):
        """
        This function returns a Python dict.
        Its keys should be 'sellers', 'orders', 'order_items' etc...
        Its values should be pandas.DataFrames loaded from csv files
        """
        data_path = Path.home() / ".workintech/olist/data/csv"

        file_paths = data_path.glob("*.csv")

        file_names = []

        for file_path in file_paths:
            key = file_path.name

            file_names.append(key)

        key_names = []

        for file in file_names:
            key = file.replace(".csv", "")
            key = key.replace("_dataset", "")
            key = key.replace("olist_", "")

            key_names.append(key)

        data = {}

        for key, file in zip(key_names, file_names):
            data[key] = pd.read_csv(data_path / file)

        return data

    def ping(self):
        """
        You call ping I print pong.
        """
        print("pong")
