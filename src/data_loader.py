import os
import pandas as pd


def load_dataset(file_path="/content/CrimeWatch/data/crime_data.csv"):

    if not os.path.exists(file_path):
        raise FileNotFoundError("Crime dataset not found!")

    try:
        df = pd.read_csv(file_path)

        if df.empty:
            raise ValueError("The CSV file is empty.")

        print("Dataset loaded successfully!")
        print("Records:", len(df))
        print("Columns:", len(df.columns))

        return df

    except pd.errors.EmptyDataError:
        raise ValueError("The CSV file is empty.")

    except pd.errors.ParserError:
        raise ValueError("Invalid CSV format.")


if __name__ == "__main__":
    print(load_dataset().head())
