import pandas as pd


def calculate_statistics(df):

    response = df["police_response_minutes"]

    return {
        "total_records": len(df),
        "mean_response_time": round(response.mean(), 2),
        "median_response_time": round(response.median(), 2),
        "standard_deviation": round(response.std(), 2),
        "minimum_response_time": int(response.min()),
        "maximum_response_time": int(response.max())
    }


def crime_frequency(df):
    return df["crime_type"].value_counts()


def city_frequency(df):
    return df["city"].value_counts()


def severity_distribution(df):
    return df["severity"].value_counts()
