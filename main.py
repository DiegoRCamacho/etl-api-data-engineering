import logging
import requests

from extract import extract_api
from transform import transform_api
from load import load


def ejecutar_etl_api(ruta_salida):

    try:
        df = extract_api()

        df_clean = transform_api(df)

        load(df_clean, ruta_salida)

        logging.info("ETL completado correctamente")

    except (ValueError, requests.exceptions.RequestException) as e:
        logging.error(f"Error en el ETL: {e}")
        raise

    finally:
        logging.info("Fin del ETL")

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    from config import RUTA_SALIDA

    ejecutar_etl_api(RUTA_SALIDA)