import pandas as pd
import pytest
import requests
from extract import extract_api
from unittest.mock import Mock

def test_extract_api_devuelve_productos(monkeypatch):

    respuesta_falsa = Mock()

    respuesta_falsa.json.return_value = {
        "products": [
            {"id": 1, "title": "Producto A"},
            {"id": 2, "title": "Producto B"}
        ],
        "total": 2
    }

    monkeypatch.setattr(
        "extract.sesion.get",
        lambda *args, **kwargs: respuesta_falsa
    )
    resultado = extract_api()

    assert isinstance(resultado, pd.DataFrame)
    assert len(resultado) == 2
    assert list(resultado["id"]) == [1, 2]
    assert list(resultado["title"]) == ["Producto A", "Producto B"]
    
def test_extract_api_paginacion(monkeypatch):

    respuestas = [
        {
            "products": [
                {"id": 1, "title": "A"},
                {"id": 2, "title": "B"}
            ],
            "total": 5
        },
        {
            "products": [
                {"id": 3, "title": "C"},
                {"id": 4, "title": "D"}
            ],
            "total": 5
        },
        {
            "products": [
                {"id": 5, "title": "E"}
            ],
            "total": 5
        }
    ]
    respuesta_falsa = Mock()
    respuesta_falsa.json.side_effect = respuestas

    peticiones = []

    def simular_get(*args, **kwargs):
        peticiones.append(kwargs["params"])
        return respuesta_falsa

    monkeypatch.setattr("extract.sesion.get", simular_get)

def test_extract_api_detecta_error_http(monkeypatch):

    respuesta_falsa = Mock()
    respuesta_falsa.raise_for_status.side_effect = (
        requests.exceptions.HTTPError("Error 500")
    )

    monkeypatch.setattr(
        "extract.sesion.get",
        lambda *args, **kwargs: respuesta_falsa
    )

    with pytest.raises(requests.exceptions.HTTPError):
        extract_api()

def test_configuracion_reintentos():

    from extract import sesion

    adaptador = sesion.get_adapter("https://")
    retry = adaptador.max_retries

    assert retry.total == 3
    assert retry.backoff_factor == 1
    assert set(retry.status_forcelist) == {
        500, 502, 503, 504
    }
    assert "GET" in retry.allowed_methods