import os
import matplotlib.pyplot as plt


OUTPUT_FOLDER = "/content/CrimeWatch/output/charts"


def create_charts(df):

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    # Chart 1: Crime frequency
    plt.figure(figsize=(9, 5))

    df["crime_type"].value_counts().plot(
        kind="bar",
        edgecolor="black"
    )

    plt.title("Crime Frequency by Type")
    plt.xlabel("Crime Type")
    plt.ylabel("Number of Records")
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig(
        os.path.join(OUTPUT_FOLDER, "crime_frequency.png")
    )

    plt.show()
    plt.close()

    # Chart 2: Severity distribution
    plt.figure(figsize=(7, 7))

    df["severity"].value_counts().plot(
        kind="pie",
        autopct="%1.1f%%"
    )

    plt.title("Crime Severity Distribution")
    plt.ylabel("")
    plt.tight_layout()

    plt.savefig(
        os.path.join(OUTPUT_FOLDER, "severity_distribution.png")
    )

    plt.show()
    plt.close()

    # Chart 3: Response time histogram
    plt.figure(figsize=(9, 5))

    plt.hist(
        df["police_response_minutes"],
        bins=10,
        edgecolor="black"
    )

    plt.title("Police Response Time Distribution")
    plt.xlabel("Response Time (Minutes)")
    plt.ylabel("Frequency")
    plt.tight_layout()

    plt.savefig(
        os.path.join(OUTPUT_FOLDER, "response_time.png")
    )

    plt.show()
    plt.close()

    print("Three charts generated successfully!")
