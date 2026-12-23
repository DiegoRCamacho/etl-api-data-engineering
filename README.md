
# ETL API Data Engineering Project

[English](README.md) | [Español](README.es.md)

## Overview

An end-to-end Python ETL pipeline that extracts product data
from a REST API, validates and transforms it, and loads it
into CSV files and PostgreSQL.

The project demonstrates practical Data Engineering skills,
including data quality, automated testing, database security,
transaction management and reproducible environments.

## Architecture

```mermaid
flowchart TD
    A[REST API - DummyJSON] --> B[Extract]
    B --> C[Transform and Validate]
    C --> D[Atomic CSV Load]
    D --> E{Database enabled?}
    E -->|Yes| F[PostgreSQL UPSERT]
    E -->|No| G[End]
    F --> G
```

## Features

- REST API extraction with pagination.
- HTTP retries and request timeouts.
- Data transformation with Pandas.
- Data quality validation.
- Atomic CSV file replacement.
- PostgreSQL integration using Psycopg 3.
- Batch UPSERT operations.
- Idempotent database loading.
- Automatic transaction rollback.
- Least privilege database access.
- Environment-based credential management.
- Structured logging.
- Command-line interface using argparse.
- Automated unit and integration testing.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Pipeline development |
| Pandas | Data transformation |
| Requests | REST API extraction |
| PostgreSQL | Relational data storage |
| Psycopg 3 | Database connectivity |
| python-dotenv | Environment configuration |
| Pytest | Automated testing |
| Git and GitHub | Version control |

## Project Structure

```text
ETL_API/
├── config.py
├── extract.py
├── transform.py
├── load.py
├── load_db.py
├── main.py
├── ETL_API.ipynb
├── sql/
│   └── schema.sql
├── tests/
│   ├── test_config.py
│   ├── test_extract.py
│   ├── test_transform.py
│   ├── test_load.py
│   ├── test_load_db.py
│   ├── test_integration.py
│   └── test_integration_db.py
├── .env.example
├── .env.test.example
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
├── README.md
└── README.es.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/DiegoRCamacho/etl-api-data-engineering.git
cd etl-api-data-engineering
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

## PostgreSQL Configuration

PostgreSQL is optional for CSV-only execution.

Create the database and application role as a PostgreSQL
administrator:

```sql
CREATE DATABASE etl_products;
CREATE ROLE etl_user WITH LOGIN;
```

Set the role password using psql:

```text
\password etl_user
```

Initialize the database schema:

```bash
psql -h localhost -U postgres -d etl_products -v ON_ERROR_STOP=1 -f sql/schema.sql
```

Connect to etl_products as an administrator and grant
the required permissions:

```sql
GRANT CONNECT ON DATABASE etl_products TO etl_user;
GRANT USAGE ON SCHEMA public TO etl_user;
GRANT SELECT, INSERT, UPDATE
ON TABLE public.products TO etl_user;
```

Copy `.env.example` to `.env` and configure the database
credentials.

Never commit real credentials to version control.

## Running the Pipeline

CSV only:

```bash
python main.py
```

CSV and PostgreSQL:

```bash
python main.py --cargar-db
```

Available command-line options:

```bash
python main.py --help
```

## Data Quality

The pipeline validates:

- Missing values.
- Duplicate product identifiers.
- Negative prices.
- Negative stock quantities.

PostgreSQL provides an additional validation layer
through primary keys, NOT NULL and CHECK constraints.

## Database Loading

The database loader uses batch UPSERT operations with
ON CONFLICT DO UPDATE.

IS DISTINCT FROM prevents unnecessary updates when
incoming records match existing records.

All records in a database load are processed within
a single transaction. If an operation fails, the
transaction is rolled back.

The database stores the latest product state.
Historical changes and source-side deletions are not
currently tracked.

CSV and PostgreSQL loads are independent operations,
not a single distributed transaction.

## Automated Testing

Run the test suite:

```bash
python -m pytest -v
```

| Test category | Tests |
|---|---:|
| Configuration | 2 |
| API extraction | 4 |
| Data transformation | 6 |
| CSV loading | 2 |
| PostgreSQL loading | 3 |
| API and CSV integration | 2 |
| PostgreSQL integration | 5 |
| Total | 24 |

PostgreSQL integration tests require a separate database
named etl_products_test and a dedicated role named
etl_test_user.

Create them using the same schema initialization process
as the main database.

Grant SELECT, INSERT, UPDATE and TRUNCATE permissions
on the test table, together with database CONNECT and
schema USAGE permissions.

Copy `.env.test.example` to `.env.test` and configure
the test credentials.

The tests verify the database and user identities before
truncating the test table.

If `.env.test` is absent, PostgreSQL integration tests
are skipped.

## Verified Results

- 194 products extracted from the API.
- 6 validated columns.
- 194 unique product identifiers.
- CSV and PostgreSQL data reconciliation completed.
- Repeated database loads with unchanged data affected
  zero rows.
- 24 automated tests passed locally.

Tested on Windows with Python 3.14 and PostgreSQL 17.

## Roadmap

- Docker containerization.
- CI/CD with GitHub Actions.
- Workflow orchestration with Apache Airflow.
- Cloud deployment with AWS.
- Data warehouse modeling.

## Author

Diego Camacho

Mechanical Engineer transitioning into Data Engineering,
with professional experience in industrial production,
ERP systems and process improvement.
