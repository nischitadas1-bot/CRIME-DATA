import os
import numpy as np
import pandas as pd


def generate_dataset():

    os.makedirs("/content/CrimeWatch/data", exist_ok=True)

    rng = np.random.default_rng(42)

    data = {
        "record_id": range(1, 251),

        "date": rng.choice(
            pd.date_range("2025-01-01", "2025-12-31"),
            size=250
        ),

        "city": rng.choice(
            ["Delhi", "Mumbai", "Bengaluru", "Chennai", "Kolkata"],
            size=250
        ),

        "crime_type": rng.choice(
            ["Theft", "Burglary", "Assault", "Fraud", "Vandalism"],
            size=250
        ),

        "area": rng.choice(
            ["Urban", "Suburban", "Rural"],
            size=250
        ),

        "severity": rng.choice(
            ["Low", "Medium", "High"],
            size=250
        ),

        "police_response_minutes": rng.integers(
            5, 121, size=250
        )
    }

    df = pd.DataFrame(data)

    # Introduce missing values for cleaning practice
    df.loc[5, "severity"] = np.nan
    df.loc[15, "city"] = np.nan
    df.loc[25, "crime_type"] = np.nan

    # Introduce one duplicate record
    df.loc[30] = df.loc[29]

    file_path = "/content/CrimeWatch/data/crime_data.csv"

    df.to_csv(file_path, index=False)

    print("Crime dataset generated successfully!")
    print("Total records:", len(df))

    return df


if __name__ == "__main__":
    generate_dataset()
