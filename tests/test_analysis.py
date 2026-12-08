import pandas as pd
import pytest

from src.analysis import (
    calculate_statistics,
    crime_frequency
)

from src.data_loader import load_dataset
from src.preprocessing import preprocess_data


@pytest.fixture
def sample_data():

    return pd.DataFrame({
        "record_id": [1, 2, 3, 4],
        "date": pd.to_datetime([
            "2025-01-01",
            "2025-01-02",
            "2025-01-03",
            "2025-01-04"
        ]),
        "city": ["Delhi", "Mumbai", "Delhi", "Chennai"],
        "crime_type": ["Theft", "Fraud", "Theft", "Assault"],
        "area": ["Urban", "Rural", "Urban", "Suburban"],
        "severity": ["Low", "Medium", "High", "Low"],
        "police_response_minutes": [10, 20, 30, 40]
    })


def test_total_records(sample_data):
    assert calculate_statistics(sample_data)["total_records"] == 4


def test_mean_response_time(sample_data):
    assert calculate_statistics(sample_data)["mean_response_time"] == 25.0


def test_minimum_response_time(sample_data):
    assert calculate_statistics(sample_data)["minimum_response_time"] == 10


def test_maximum_response_time(sample_data):
    assert calculate_statistics(sample_data)["maximum_response_time"] == 40


def test_crime_frequency(sample_data):
    assert crime_frequency(sample_data)["Theft"] == 2


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        load_dataset("/content/CrimeWatch/data/missing_file.csv")


def test_preprocessing(sample_data):

    sample_data.loc[0, "city"] = None

    result = preprocess_data(sample_data)

    assert result["city"].isnull().sum() == 0
