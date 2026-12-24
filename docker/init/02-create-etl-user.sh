#!/bin/bash

set -e

: "${ETL_DB_PASSWORD:?Falta configurar ETL_DB_PASSWORD}"

psql -v ON_ERROR_STOP=1 \
    --username "$POSTGRES_USER" \
    --dbname "$POSTGRES_DB" \
    --set=etl_password="$ETL_DB_PASSWORD" <<'SQL'

CREATE ROLE etl_user LOGIN PASSWORD :'etl_password';

GRANT CONNECT ON DATABASE etl_products_docker TO etl_user;

GRANT USAGE ON SCHEMA public TO etl_user;

GRANT SELECT, INSERT, UPDATE ON public.products TO etl_user;

SQL