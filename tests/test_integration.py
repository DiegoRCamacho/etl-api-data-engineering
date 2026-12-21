import threading
import json
import pandas as pd

from main import ejecutar_etl_api
from http.server import BaseHTTPRequestHandler, HTTPServer
from extract import extract_api

class ServidorPrueba(BaseHTTPRequestHandler):

    peticiones = 0

    def do_GET(self):

        ServidorPrueba.peticiones += 1

        if ServidorPrueba.peticiones <= 2:
            self.send_response(500)
            self.end_headers()
            return

        datos = {
            "products": [
                {
                    "id": 1,
                    "title": "Producto A",
                    "category": "electronics",
                    "price": 100,
                    "rating": 4.5,
                    "stock": 20,
                    "description": "Producto de prueba"
                }
            ],
            "total": 1
        }

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

        self.wfile.write(json.dumps(datos).encode("utf-8"))

def test_extract_api_reintentos(monkeypatch):

    ServidorPrueba.peticiones = 0

    servidor = HTTPServer(
        ("127.0.0.1", 0),
        ServidorPrueba
    )

    hilo = threading.Thread(
        target=servidor.serve_forever,
        daemon=True
    )

    hilo.start()

    puerto = servidor.server_port

    url = f"http://127.0.0.1:{puerto}/products"

    from extract import sesion

    monkeypatch.setattr("extract.URL_API", url)

    monkeypatch.setitem(
        sesion.adapters,
        "http://",
        sesion.get_adapter("https://")
    )

    try:
        resultado = extract_api()

        assert ServidorPrueba.peticiones == 3
        assert len(resultado) == 1
        assert resultado["id"].tolist() == [1]

    finally:
        servidor.shutdown()
        servidor.server_close()
        hilo.join()

def test_etl_completo(monkeypatch, tmp_path):

    ServidorPrueba.peticiones = 0

    servidor = HTTPServer(
        ("127.0.0.1", 0),
        ServidorPrueba
    )

    hilo = threading.Thread(
        target=servidor.serve_forever,
        daemon=True
    )

    hilo.start()

    try:
        from extract import sesion

        puerto = servidor.server_port
        url = f"http://127.0.0.1:{puerto}/products"

        monkeypatch.setattr("extract.URL_API", url)

        monkeypatch.setitem(
            sesion.adapters,
            "http://",
            sesion.get_adapter("https://")
        )

        ruta_salida = tmp_path / "productos.csv"

        ejecutar_etl_api(ruta_salida)
        assert ruta_salida.exists()

        df = pd.read_csv(ruta_salida)

        assert df.shape[0] == 1
        assert df.shape[1] == 6
        assert list(df.columns) == [
            "id",
            "title",
            "category",
            "price",
            "rating",
            "stock"
        ]

        assert df.iloc[0]["id"] == 1
        assert df.iloc[0]["title"] == "Producto A"
        assert df.iloc[0]["category"] == "electronics"
        assert df.iloc[0]["price"] == 100
        assert df.iloc[0]["rating"] == 4.5
        assert df.iloc[0]["stock"] == 20
    finally:
        servidor.shutdown()
        servidor.server_close()
        hilo.join()