import os
from dotenv import load_dotenv

load_dotenv()

# Configuración de la API
URL_API = "https://dummyjson.com/products"
LIMIT = 30
TIMEOUT = 30
RUTA_SALIDA = os.getenv("RUTA_SALIDA", "productos_limpios.csv")

# Configuración de PostgreSQL
DB_HOST = os.getenv("DB_HOST")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
def validar_config_db():
    variables = {
        "DB_HOST": DB_HOST,
        "DB_NAME": DB_NAME,
        "DB_USER": DB_USER,
        "DB_PASSWORD": DB_PASSWORD
    }

    faltantes = [
        nombre
        for nombre, valor in variables.items()
        if not valor
    ]

    if faltantes:
        raise ValueError(
            f"Variables de entorno obligatorias sin configurar: {', '.join(faltantes)}"
        )