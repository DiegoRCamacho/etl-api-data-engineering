from unittest.mock import Mock, MagicMock
import pandas as pd
import load_db
import pytest
import psycopg

def test_load_db_ejecuta_upsert(monkeypatch):

    df = pd.DataFrame({
        "id": [1, 2],
        "title": ["Monitor", "Teclado"],
        "category": ["electronics", "electronics"],
        "price": [150.0, 45.0],
        "rating": [4.5, 4.2],
        "stock": [10, 25]
    })

    conexion_simulada = MagicMock()
    cursor_simulado = MagicMock()

    conexion_simulada.__enter__.return_value = conexion_simulada

    conexion_simulada.cursor.return_value.__enter__.return_value = cursor_simulado

    cursor_simulado.rowcount = 2

    monkeypatch.setattr(
        load_db,
        "conectar_db",
        Mock(return_value=conexion_simulada)
    )

    resultado = load_db.load_db(df)

    registros_esperados = [
        (1, "Monitor", "electronics", 150.0, 4.5, 10),
        (2, "Teclado", "electronics", 45.0, 4.2, 25)
    ]

    cursor_simulado.executemany.assert_called_once_with(
        load_db.SQL_UPSERT,
        registros_esperados
    )

    assert resultado == 2

def test_conectar_db(monkeypatch):
    conexion_simulada = Mock()

    conectar_simulado = Mock(
        return_value=conexion_simulada
    )

    monkeypatch.setattr(
        load_db.psycopg,
        "connect",
        conectar_simulado
    )

    monkeypatch.setattr(
        load_db,
        "validar_config_db",
        Mock()
    )

    resultado = load_db.conectar_db()

    assert resultado is conexion_simulada

    conectar_simulado.assert_called_once_with(
        host=load_db.DB_HOST,
        port=load_db.DB_PORT,
        dbname=load_db.DB_NAME,
        user=load_db.DB_USER,
        password=load_db.DB_PASSWORD,
        connect_timeout=5
    )
def test_load_db_propaga_error(monkeypatch):

    df = pd.DataFrame({
        "id": [1],
        "title": ["Monitor"],
        "category": ["electronics"],
        "price": [150.0],
        "rating": [4.5],
        "stock": [10]
    })

    conexion_simulada = MagicMock()
    cursor_simulado = MagicMock()

    conexion_simulada.__enter__.return_value = conexion_simulada

    conexion_simulada.cursor.return_value.__enter__.return_value = cursor_simulado

    cursor_simulado.executemany.side_effect = (
        psycopg.OperationalError("Conexión perdida")
    )

    monkeypatch.setattr(
        load_db,
        "conectar_db",
        Mock(return_value=conexion_simulada)
    )

    with pytest.raises(
        psycopg.OperationalError,
        match="Conexión perdida"
    ):
        load_db.load_db(df)

    conexion_simulada.__exit__.assert_called_once()