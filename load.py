import os
import pandas as pd
import logging
from pathlib import Path

def load(df, ruta_salida):
    ruta_salida = Path(ruta_salida)
    ruta_temporal = ruta_salida.with_suffix(ruta_salida.suffix + ".tmp")

    logging.info("Iniciando carga temporal")

    try:
        df.to_csv(
            ruta_temporal,
            index=False,
            encoding="utf-8-sig"
        )

        if not os.path.exists(ruta_temporal):
            raise ValueError("El archivo temporal no existe")

        df_comprobacion = pd.read_csv(ruta_temporal)

        if df_comprobacion.shape != df.shape:
            raise ValueError("Los datos guardados no coinciden")

        os.replace(ruta_temporal, ruta_salida)

        logging.info(f"Datos guardados correctamente en {ruta_salida}")

    finally:
        if os.path.exists(ruta_temporal):
            os.remove(ruta_temporal)