import requests
import pandas as pd
import logging

from config import URL_API, LIMIT, TIMEOUT

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


reintentos = Retry(
    total=3,
    backoff_factor=1,
    status_forcelist=[500, 502, 503, 504],
    allowed_methods=["GET"]
)

sesion = requests.Session()

adaptador = HTTPAdapter(max_retries=reintentos)

sesion.mount("https://", adaptador)


def extract_api():

    logging.info("Iniciando extracción desde API")

    productos_totales = []
    skip = 0

    while True:

        respuesta = sesion.get(
            URL_API,
            params={"limit": LIMIT, "skip": skip},
            timeout=TIMEOUT
        )

        respuesta.raise_for_status()

        datos = respuesta.json()

        productos = datos["products"]

        productos_totales.extend(productos)

        skip += LIMIT

        if skip >= datos["total"]:
            break

    df = pd.DataFrame(productos_totales)

    logging.info(f"Datos extraídos: {df.shape[0]} filas")

    return df