import logging


def validar_productos(df):

    if df.isna().sum().sum() > 0:
        raise ValueError("Existen valores nulos")

    if df["id"].duplicated().any():
        raise ValueError("Existen productos duplicados")

    #if (df["price"] < 0).any():
    #    raise ValueError("Existen precios negativos")

    if (df["stock"] < 0).any():
        raise ValueError("Existen existencias negativas")

    logging.info("Validación de productos completada")


def transform_api(df):

    logging.info("Iniciando transformación")

    columnas = [
        "id",
        "title",
        "category",
        "price",
        "rating",
        "stock"
    ]

    df = df[columnas].copy()

    validar_productos(df)

    logging.info(f"Columnas conservadas: {df.shape[1]}")

    return df