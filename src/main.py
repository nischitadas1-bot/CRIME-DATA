import os

from src.generate_dataset import generate_dataset
from src.data_loader import load_dataset
from src.preprocessing import preprocess_data

from src.analysis import calculate_statistics
from src.visualization import create_charts
from src.report_generator import generate_report


def main():

    print("\\n================================")
    print(" CRIMEWATCH DATA ANALYSIS SYSTEM")
    print("================================\\n")

    # Generate dataset
    generate_dataset()

    # Load dataset
    df = load_dataset()

    # Preprocess dataset
    cleaned_df = preprocess_data(df)

    # Save cleaned dataset
    cleaned_path = (
        "/content/CrimeWatch/output/cleaned_crime_data.csv"
    )

    cleaned_df.to_csv(cleaned_path, index=False)

    # Statistical analysis
    print("\\nSTATISTICAL ANALYSIS")

    statistics = calculate_statistics(cleaned_df)

    for key, value in statistics.items():
        print(key, ":", value)

    print("\\nCRIME FREQUENCY")
    print(cleaned_df["crime_type"].value_counts())

    print("\\nCITY FREQUENCY")
    print(cleaned_df["city"].value_counts())

    # Generate charts
    create_charts(cleaned_df)

    # Generate report
    report_path = generate_report(cleaned_df)

    print("\\nReport saved at:", report_path)

    print("\\n================================")
    print(" CRIMEWATCH EXECUTION COMPLETED")
    print("================================")


if __name__ == "__main__":
    main()
