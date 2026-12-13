[🇬🇧 English](README.md) | [🇪🇸 Español](README.es.md)

# API Data Engineering – ETL Pipeline

## Project Overview

This project implements an end-to-end ETL (Extract, Transform, Load) pipeline using Python.

It extracts product data from the DummyJSON REST API, validates and transforms the data using Pandas, and exports the cleaned dataset to a CSV file.

The project follows a modular structure, separating extraction, transformation, loading, configuration, and orchestration.

## Architecture

The pipeline follows these steps:

1. **Extract:** Retrieve all available products from the REST API using pagination.
2. **Transform:** Select relevant columns and validate data quality.
3. **Load:** Export the cleaned dataset to CSV using a temporary file and atomic replacement.
4. **Orchestration:** Execute the complete pipeline through a central entry point.

## Technologies Used

- Python
- Pandas
- Requests
- REST APIs
- JSON
- Logging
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
├── .gitignore
└── README.md
```

## Data Quality Checks

The transformation stage includes the following validations:

- Missing values
- Duplicate product IDs
- Negative prices
- Negative stock quantities

## Error Handling and Reliability

- Automatic retries for selected HTTP errors.
- Request timeouts.
- HTTP response validation.
- Logging throughout the pipeline.
- Temporary file validation before final replacement.

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/DiegoRCamacho/etl-api-data-engineering.git
```

2. Install dependencies:

```bash
pip install pandas requests
```

3. Run the pipeline:

```bash
python main.py
```

The pipeline generates `productos_limpios.csv` containing the transformed product data.

## Learning Objectives

This project demonstrates practical knowledge of:

- ETL pipeline development.
- API data extraction and pagination.
- Data transformation with Pandas.
- Data quality validation.
- Modular Python development.
- Logging and error handling.
- Version control with Git and GitHub.

## Data Source

[DummyJSON API](https://dummyjson.com/products)
