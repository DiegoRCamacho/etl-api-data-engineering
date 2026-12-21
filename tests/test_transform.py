import pandas as pd
import pytest

from transform import validar_productos, transform_api

def test_validar_productos_detecta_nulos():

    df = pd.DataFrame({
        "id": [1, 2, 3],
        "price": [10, 20, 30],
        "stock": [5, None, 15]
    })

    with pytest.raises(ValueError):
        validar_productos(df)

def test_validar_productos_acepta_datos_correctos():

    df = pd.DataFrame({
        "id": [1, 2, 3],
        "price": [10, 20, 30],
        "stock": [5, 10, 15]
    })

    validar_productos(df)

def test_validar_productos_detecta_duplicados():

    df = pd.DataFrame({
        "id": [1, 2, 2],
        "price": [10, 20, 30],
        "stock": [5, 10, 15]
    })

    with pytest.raises(ValueError):
        validar_productos(df)

def test_validar_productos_detecta_precios_negativos():
    df = pd.DataFrame({
        "id": [1, 2, 3],
        "price": [10, -20, 30],
        "stock": [5, 10, 15]
    })

    with pytest.raises(ValueError) as exc_info:
        validar_productos(df)

    assert str(exc_info.value) == "Existen precios negativos"
        
def test_validar_productos_detecta_stock_negativo():

    df = pd.DataFrame({
        "id": [1, 2, 3],
        "price": [10, 20, 30],
        "stock": [5, 10, -15]
    })
    with pytest.raises(ValueError) as exc_info:
        validar_productos(df)
        
def test_transform_api_devuelve_seis_columnas():
    df = pd.DataFrame({
        "id": [1, 2],
        "title": ["Producto A", "Producto B"],
        "category": ["beauty", "electronics"],
        "price": [10, 20],
        "rating": [4.5, 3.8],
        "stock": [5, 10],
        "description": ["Texto A", "Texto B"]
    })

    resultado = transform_api(df)

    columnas_esperadas = [
        "id", "title", "category", "price", "rating", "stock"
    ]

    assert list(resultado.columns) == columnas_esperadas

