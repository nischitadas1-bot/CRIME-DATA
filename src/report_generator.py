import os
from datetime import datetime

from src.analysis import (
    calculate_statistics,
    crime_frequency,
    city_frequency,
    severity_distribution
)


def generate_report(df):

    output_folder = "/content/CrimeWatch/output"
    os.makedirs(output_folder, exist_ok=True)

    report_path = os.path.join(
        output_folder,
        "crime_analysis_report.txt"
    )

    stats = calculate_statistics(df)

    with open(report_path, "w") as file:

        file.write("CRIMEWATCH ANALYSIS REPORT\\n")
        file.write("===========================\\n")

        file.write(
            "Generated on: "
            + datetime.now().strftime("%d-%m-%Y %H:%M")
            + "\\n\\n"
        )

        file.write("1. GENERAL STATISTICS\\n")

        for key, value in stats.items():
            file.write(str(key) + ": " + str(value) + "\\n")

        file.write("\\n2. CRIME FREQUENCY\\n")
        file.write(crime_frequency(df).to_string())

        file.write("\\n\\n3. CITY FREQUENCY\\n")
        file.write(city_frequency(df).to_string())

        file.write("\\n\\n4. SEVERITY DISTRIBUTION\\n")
        file.write(severity_distribution(df).to_string())

    print("Analysis report generated!")
    return report_path
