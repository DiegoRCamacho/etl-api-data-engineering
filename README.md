# ETL API Data Engineering Project

[English](README.md) | [Español](README.es.md)

[![CI](https://github.com/DiegoRCamacho/etl-api-data-engineering/actions/workflows/ci.yaml/badge.svg?branch=main)](https://github.com/DiegoRCamacho/etl-api-data-engineering/actions/workflows/ci.yaml)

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

## Docker and Docker Compose

The project supports containerized execution using Docker
and Docker Compose, providing a reproducible environment
without requiring a local Python or PostgreSQL installation.

### Architecture

```text
REST API (DummyJSON)
        |
        v
Python ETL Container
        |
        +----> CSV (Bind Mount)
        |
        v
PostgreSQL Container
        |
        v
Persistent Docker Volume
```

### Prerequisites

- Docker
- Docker Compose
- Docker Desktop running on Windows

### Environment configuration

Copy the environment templates using PowerShell:

```powershell
Copy-Item .env.docker.example .env.docker
Copy-Item .env.etl.docker.example .env.etl.docker
```

Configure the PostgreSQL administrator password and the ETL
user password.

ETL_DB_PASSWORD in .env.docker must match DB_PASSWORD
in .env.etl.docker.

Actual credentials must never be committed to GitHub.

### Run the pipeline

```bash
docker compose up --build -d
```

Docker Compose automatically:

- Builds the Python ETL image.
- Creates the internal Docker network.
- Creates a persistent PostgreSQL volume.
- Initializes the database on first startup.
- Creates the database schema.
- Creates a dedicated ETL user with restricted permissions.
- Waits for PostgreSQL to become healthy.
- Executes the ETL pipeline.
- Exports the transformed data to CSV and PostgreSQL.

### Monitoring

```bash
docker compose ps -a
docker compose logs db
docker compose logs etl
```

### Database verification

```bash
docker compose exec db psql -U postgres -d etl_products_docker -c "SELECT COUNT(*) FROM products;"
```

### Stop the infrastructure

```bash
docker compose down
```

The database volume is preserved when containers are removed.

Do not use the -v option unless you intentionally want to
delete the persistent database volume.

### Validation results

- 194 products successfully extracted and loaded.
- 6 validated columns.
- Automatic database and user initialization.
- Successful container-to-container communication.
- Persistent data after container recreation.
- Zero unnecessary database updates on repeated execution
  with unchanged source data.
- 24 automated tests passed in the local Python environment.

### Limitations

- Database initialization scripts only run on an empty volume.
- Changing environment passwords does not automatically
  update existing database credentials.
- Environment files are intended for local development.
- Production deployments require additional security
  hardening and dedicated secret management.
  ## Continuous Integration (CI)

The project uses GitHub Actions to automatically validate code quality and application build integrity on every push to `main` and pull request targeting `main`.

### Automated workflow

- Python 3.14 environment setup.
- Dependency installation and pip caching.
- Dependency consistency checks.
- PostgreSQL 17 service container.
- Automated test database and restricted database user initialization.
- Execution of 24 unit and integration tests.
- Docker image build validation.
- Docker container startup smoke test.
- Restricted GitHub token permissions.

### Regression testing

The CI workflow was validated by deliberately introducing a negative-price validation regression in an isolated branch.

GitHub Actions detected the failing test. After restoring the validation, the workflow passed and the changes were merged into `main` through a pull request.

### Security and reproducibility

The workflow uses temporary PostgreSQL credentials exclusively for testing. Production credentials are not stored in the repository.

The smoke test verifies application startup without depending on external API availability.

Continuous deployment (CD) is planned for a future cloud infrastructure implementation.

## Roadmap

- CI/CD with GitHub Actions.
- Workflow orchestration with Apache Airflow.
- Cloud deployment with AWS.
- Data warehouse modeling.

## Author

Diego Camacho

Mechanical Engineer transitioning into Data Engineering,
with professional experience in industrial production,
ERP systems and process improvement.
