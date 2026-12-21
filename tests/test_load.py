import pandas as pd
from load import load
import pytest

def test_load_crea_archivo_csv(tmp_path):
    df = pd.DataFrame({
        "id": [1, 2],
        "price": [10, 20]
    })

    ruta_salida = tmp_path / "productos.csv"

    load(df, ruta_salida)

    assert ruta_salida.exists()
    
    df_guardado = pd.read_csv(ruta_salida)

    pd.testing.assert_frame_equal(df, df_guardado)

def test_load_elimina_temporal_si_falla(tmp_path, monkeypatch):
    df = pd.DataFrame({
        "id": [1, 2],
        "price": [10, 20]
    })

    ruta_salida = tmp_path / "productos.csv"

    def provocar_error(*args, **kwargs):
        raise ValueError("Error simulado de escritura")

    monkeypatch.setattr(pd.DataFrame, "to_csv", provocar_error)

    with pytest.raises(ValueError):
        load(df, ruta_salida)

    ruta_temporal = ruta_salida.with_suffix(".csv.tmp")

    assert not ruta_temporal.exists()