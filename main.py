import logging
import requests
import argparse

from extract import extract_api
from transform import transform_api
import psycopg
from load_db import load_db
from load import load


def ejecutar_etl_api(ruta_salida, cargar_db=False):
    try:
        logging.info("Iniciando ETL")

        df = extract_api()

        df = transform_api(df)

        load(df, ruta_salida)

        if cargar_db:
            load_db(df)

        logging.info("ETL completado correctamente")

    except (
        ValueError,
        requests.exceptions.RequestException,
        psycopg.Error
    ) as error:
        logging.error(f"Error durante el ETL: {error}")
        raise

    finally:
        logging.info("Fin del ETL")

if __name__ == "__main__":

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    from config import RUTA_SALIDA

    parser = argparse.ArgumentParser(
        description="Pipeline ETL de productos desde API REST"
    )

    parser.add_argument(
        "--cargar-db",
        action="store_true",
        help="Cargar también los datos en PostgreSQL"
    )

    args = parser.parse_args()

    ejecutar_etl_api(
        RUTA_SALIDA,
        cargar_db=args.cargar_db
    )
  