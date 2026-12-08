# CrimeWatch
## Crime and Public Safety Data Analysis System

### Introduction
CrimeWatch is a Python-based data analysis application
that analyses simulated crime and public safety data.

### Features
- Generates 250 simulated crime records.
- Reads CSV datasets.
- Handles missing values.
- Removes duplicate records.
- Calculates statistical measures.
- Analyses crime frequency and severity.
- Generates three Matplotlib charts.
- Produces an analysis report.
- Performs automated pytest testing.

### Technologies
- Python
- NumPy
- pandas
- Matplotlib
- pytest
- Google Colab

### Dataset
The dataset contains 250 simulated records and seven attributes.

The data is fictional and does not represent actual crime
patterns or police performance.

### Execution
Run the application using:

python -m src.main

Run the tests using:

python -m pytest tests -v

### Output
- Cleaned CSV dataset
- Three visualisation charts
- Text analysis report

### Limitations
The dataset is simulated and cannot establish actual
crime trends or police response performance.

### Future Scope
Interactive dashboards, larger datasets and additional
statistical analysis may be introduced.

### Dataset Attributes

The CrimeWatch dataset contains 250 simulated crime records
with the following seven attributes:

| Attribute | Description |
|---|---|
| record_id | Unique identification number |
| date | Date of the recorded incident |
| city | City where the incident is recorded |
| crime_type | Category of crime |
| area | Type of geographical area |
| severity | Severity level of the incident |
| police_response_minutes | Simulated police response time |

### Data Analysis Methodology

The system performs the following operations:

1. Loads the crime dataset using pandas.
2. Identifies missing values.
3. Removes duplicate records.
4. Handles missing and invalid values.
5. Calculates mean, median, standard deviation,
   minimum and maximum response times.
6. Analyses crime frequency and severity.
7. Generates graphical representations using Matplotlib.

### Project Limitations

The dataset is artificially generated for academic purposes.
It does not represent actual crime statistics or real police
response performance.

The analysis should therefore be understood as a demonstration
of Python-based data analysis techniques.

### Future Enhancements

- Support for additional dataset formats such as JSON.
- Interactive crime data dashboards.
- More advanced statistical analysis.
- Analysis of larger datasets from authorised sources.

