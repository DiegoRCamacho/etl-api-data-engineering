[🇬🇧 English](README.md) | [🇪🇸 Español](README.es.md)

# API Data Engineering – ETL Pipeline

## Project Overview

This project implements an end-to-end ETL (Extract, Transform, Load) pipeline using Python.

It extracts product data from the DummyJSON REST API, validates and transforms the data using Pandas, and exports the cleaned dataset to a CSV file.

The project follows a modular architecture and incorporates automated testing, error handling, retry mechanisms, logging, and dependency management.

## Architecture

```text
REST API (DummyJSON)
        |
        v
     Extract
        |
        v
    Transform
        |
        v
 Data Validation
        |
        v
       Load
        |
        v
    CSV Output
```

1. **Extract:** Retrieve all available products using API pagination.
2. **Transform:** Select relevant columns and validate data quality.
3. **Load:** Export the cleaned dataset using a temporary file and atomic replacement.
4. **Orchestration:** Execute the complete pipeline through a central entry point.

## Technologies Used

- Python 3.14
- Pandas
- Requests
- urllib3
- REST APIs
- JSON
- Pytest
- Jupyter Notebook
- Logging
- Python virtual environments
- Git and GitHub

## Project Structure

```text
ETL_API/
│
├── config.py
├── extract.py
├── transform.py
├── load.py
├── main.py
├── ETL_API.ipynb
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
├── README.md
├── README.es.md
│
└── tests/
    ├── test_extract.py
    ├── test_transform.py
    ├── test_load.py
    └── test_integration.py
```

## Data Quality Checks

The transformation stage includes the following validations:

- Missing values.
- Duplicate product IDs.
- Negative prices.
- Negative stock quantities.
- Selection of required columns.

## Error Handling and Reliability

- Automatic retries for selected HTTP errors.
- Progressive retry backoff.
- Request timeouts.
- HTTP response validation.
- Logging throughout the pipeline.
- Temporary file validation before final replacement.
- Automatic temporary file cleanup.

## Installation

### Requirements

- Python 3.14
- Git

### Clone the repository

```bash
git clone https://github.com/DiegoRCamacho/etl-api-data-engineering.git
cd etl-api-data-engineering
```

### Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment on Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

### Install production dependencies

```bash
python -m pip install -r requirements.txt
```

### Install development dependencies

```bash
python -m pip install -r requirements-dev.txt
```

## Run the ETL Pipeline

```bash
python main.py
```

The pipeline generates `productos_limpios.csv` containing the transformed product data.

The output includes the following columns:

- id
- title
- category
- price
- rating
- stock

## Automated Testing

Install the development dependencies before running the tests.

```bash
python -m pytest -v
```

### Test Coverage

| Component | Tests |
|-----------|------:|
| Extraction | 4 |
| Transformation | 6 |
| Loading | 2 |
| Integration | 2 |
| Total | 14 |

Latest verified result:

```text
14 passed
```

The automated tests cover:

- API extraction and pagination.
- HTTP error handling.
- Retry configuration.
- Recovery from HTTP failures.
- Data transformation.
- Data quality validation.
- CSV creation and content verification.
- Temporary file cleanup.
- End-to-end pipeline integration.

Unit tests use mocking to simulate external dependencies.

Integration tests use a controlled local HTTP server to verify real HTTP requests and retry behavior without relying on external API availability.

## Dependency Management

The project separates production and development dependencies:

- `requirements.txt`: pipeline execution.
- `requirements-dev.txt`: testing and notebook development.

Direct dependency versions are pinned to improve reproducibility.

Validate installed dependencies with:

```bash
python -m pip check
```

Latest verified result:

```text
No broken requirements found.
```

## Technical Skills Demonstrated

- ETL pipeline development.
- REST API integration.
- Automated data extraction and pagination.
- Data transformation with Pandas.
- Data quality validation.
- Modular Python development.
- Exception handling and logging.
- HTTP retry mechanisms.
- Unit and integration testing.
- Mocking and monkeypatching.
- Dependency management.
- Virtual environment configuration.
- Version control with Git and GitHub.

## Project Roadmap

- [x] API extraction and pagination
- [x] Data transformation and validation
- [x] Reliable CSV loading
- [x] Logging and error handling
- [x] Unit and integration testing
- [x] Dependency management
- [ ] PostgreSQL integration
- [ ] Data modeling
- [ ] Docker containerization
- [ ] CI/CD with GitHub Actions
- [ ] Apache Airflow orchestration
- [ ] AWS cloud deployment

## Data Source

[DummyJSON API](https://dummyjson.com/products)