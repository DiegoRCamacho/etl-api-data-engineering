import psycopg
import logging

from config import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD,
    validar_config_db
)


def conectar_db():
    validar_config_db()

    logging.info("Conectando a PostgreSQL")

    conexion = psycopg.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        connect_timeout=5
    )

    logging.info("Conexión a PostgreSQL establecida")

    return conexion
SQL_UPSERT = """
    INSERT INTO products (id, title, category, price, rating, stock)
    VALUES (%s, %s, %s, %s, %s, %s)
    ON CONFLICT (id)
    DO UPDATE SET
        title = EXCLUDED.title,
        category = EXCLUDED.category,
        price = EXCLUDED.price,
        rating = EXCLUDED.rating,
        stock = EXCLUDED.stock
    WHERE
        products.title IS DISTINCT FROM EXCLUDED.title
        OR products.category IS DISTINCT FROM EXCLUDED.category
        OR products.price IS DISTINCT FROM EXCLUDED.price
        OR products.rating IS DISTINCT FROM EXCLUDED.rating
        OR products.stock IS DISTINCT FROM EXCLUDED.stock
"""
def load_db(df):
    logging.info("Iniciando carga en PostgreSQL")

    columnas = ["id", "title", "category", "price", "rating", "stock"]

    registros = list(
        df[columnas].itertuples(index=False, name=None)
    )

    with conectar_db() as conexion:
        with conexion.cursor() as cursor:
            cursor.executemany(SQL_UPSERT, registros)

            filas_afectadas = cursor.rowcount

    logging.info(f"Registros recibidos: {len(registros)}")
    logging.info(f"Filas insertadas o actualizadas: {filas_afectadas}")

    return filas_afectadas