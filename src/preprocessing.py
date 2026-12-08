import pandas as pd


def preprocess_data(df):

    print("\\nStarting data preprocessing...")

    df = df.copy()

    print("\\nMissing values before cleaning:")
    print(df.isnull().sum())

    # Remove duplicate records
    df = df.drop_duplicates()

    # Handle missing categorical values
    df["city"] = df["city"].fillna("Unknown")
    df["crime_type"] = df["crime_type"].fillna("Unknown")
    df["severity"] = df["severity"].fillna("Medium")
    df["area"] = df["area"].fillna("Unknown")

    # Convert numerical and date columns
    df["record_id"] = pd.to_numeric(
        df["record_id"], errors="coerce"
    )

    df["date"] = pd.to_datetime(
        df["date"], errors="coerce"
    )

    df["police_response_minutes"] = pd.to_numeric(
        df["police_response_minutes"], errors="coerce"
    )

    # Replace invalid response times with median
    median_value = df["police_response_minutes"].median()

    if pd.isna(median_value):
        raise ValueError("No valid response time values available.")

    df["police_response_minutes"] = (
        df["police_response_minutes"].fillna(median_value)
    )

    # Remove rows with invalid essential values
    df = df.dropna(
        subset=["record_id", "date"]
    )

    df["record_id"] = df["record_id"].astype(int)

    df["police_response_minutes"] = (
        df["police_response_minutes"].astype(int)
    )

    print("\\nMissing values after cleaning:")
    print(df.isnull().sum())

    print("\\nPreprocessing completed!")
    print("Final records:", len(df))

    return df


if __name__ == "__main__":

    from src.data_loader import load_dataset
    import os

    cleaned = preprocess_data(load_dataset())

    os.makedirs("/content/CrimeWatch/output", exist_ok=True)

    cleaned.to_csv(
        "/content/CrimeWatch/output/cleaned_crime_data.csv",
        index=False
    )
