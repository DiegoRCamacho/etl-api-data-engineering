from pathlib import Path

import pytest
import psycopg
import pandas as pd
import load_db
import config
from dotenv import dotenv_values


@pytest.fixture
def conexion_test():

    ruta = Path(__file__).resolve().parents[1] / ".env.test"

    if not ruta.exists():
        pytest.skip("No existe el archivo .env.test")

    config = dotenv_values(ruta)

    if (
        config.get("DB_NAME") != "etl_products_test"
        or config.get("DB_USER") != "etl_test_user"
    ):
        raise ValueError("Configuración de pruebas insegura")

    with psycopg.connect(
        host=config["DB_HOST"],
        port=int(config["DB_PORT"]),
        dbname=config["DB_NAME"],
        user=config["DB_USER"],
        password=config["DB_PASSWORD"],
        connect_timeout=5
    ) as conexion:

        identidad = conexion.execute(
            "SELECT current_database(), current_user"
        ).fetchone()

        if identidad != ("etl_products_test", "etl_test_user"):
            raise ValueError("Conexión de pruebas insegura")

        conexion.execute("TRUNCATE TABLE public.products")
        conexion.commit()

        try:
            yield conexion
        finally:
            conexion.rollback()
            conexion.execute("TRUNCATE TABLE public.products")
            conexion.commit()
@pytest.fixture
def configurar_db_test(conexion_test, monkeypatch):

    configuracion = dotenv_values(
        Path(__file__).resolve().parents[1] / ".env.test"
    )

    variables = {
        "DB_HOST": configuracion["DB_HOST"],
        "DB_PORT": int(configuracion["DB_PORT"]),
        "DB_NAME": configuracion["DB_NAME"],
        "DB_USER": configuracion["DB_USER"],
        "DB_PASSWORD": configuracion["DB_PASSWORD"]
    }

    for nombre, valor in variables.items():
        monkeypatch.setattr(config, nombre, valor)
        monkeypatch.setattr(load_db, nombre, valor)
def test_tabla_inicialmente_vacia(conexion_test):

    resultado = conexion_test.execute(
        "SELECT COUNT(*) FROM public.products"
    ).fetchone()

    assert resultado[0] == 0
def test_insertar_productos(conexion_test, configurar_db_test):

    df = pd.DataFrame({
        "id": [1, 2],
        "title": ["Monitor", "Teclado"],
        "category": ["electronics", "electronics"],
        "price": [150.0, 45.0],
        "rating": [4.5, 4.2],
        "stock": [10, 25]
    })

    filas_afectadas = load_db.load_db(df)

    resultado = conexion_test.execute(
        "SELECT id, stock FROM public.products ORDER BY id"
    ).fetchall()

    assert filas_afectadas == 2
    assert resultado == [(1, 10), (2, 25)]
def test_actualizar_productos(conexion_test, configurar_db_test):

    df = pd.DataFrame({
        "id": [1],
        "title": ["Monitor"],
        "category": ["electronics"],
        "price": [150.0],
        "rating": [4.5],
        "stock": [10]
    })

    assert load_db.load_db(df) == 1

    df.loc[0, "price"] = 180.0
    df.loc[0, "stock"] = 25

    assert load_db.load_db(df) == 1

    resultado = conexion_test.execute(
        "SELECT id, price, stock FROM public.products"
    ).fetchall()

    assert resultado == [(1, 180, 25)]

def test_load_db_idempotencia(conexion_test, configurar_db_test):

    df = pd.DataFrame({
        "id": [1, 2],
        "title": ["Monitor", "Teclado"],
        "category": ["electronics", "electronics"],
        "price": [150.0, 45.0],
        "rating": [4.5, 4.2],
        "stock": [10, 25]
    })

    # Primera carga
    assert load_db.load_db(df) == 2

    # Segunda carga con datos idénticos
    assert load_db.load_db(df) == 0

    # Tercera carga con datos idénticos
    assert load_db.load_db(df) == 0

    resultado = conexion_test.execute(
        "SELECT COUNT(*) FROM public.products"
    ).fetchone()

    assert resultado[0] == 2

def test_load_db_rollback(conexion_test, configurar_db_test):

    df = pd.DataFrame({
        "id": [1, 2, 3],
        "title": ["Monitor", "Teclado", "Ratón"],
        "category": ["electronics"] * 3,
        "price": [150.0, 45.0, -20.0],
        "rating": [4.5, 4.2, 4.3],
        "stock": [10, 25, 15]
    })

    with pytest.raises(psycopg.errors.CheckViolation):
        load_db.load_db(df)

    resultado = conexion_test.execute(
        "SELECT COUNT(*) FROM public.products"
    ).fetchone()

    assert resultado[0] == 0