import pytest
import config


def test_validar_config_db_sin_password(monkeypatch):

    monkeypatch.setattr(config, "DB_HOST", "localhost")
    monkeypatch.setattr(config, "DB_NAME", "etl_products")
    monkeypatch.setattr(config, "DB_USER", "etl_user")
    monkeypatch.setattr(config, "DB_PASSWORD", None)

    with pytest.raises(ValueError, match="DB_PASSWORD"):
        config.validar_config_db()

def test_validar_config_db_correcta(monkeypatch):

    monkeypatch.setattr(config, "DB_HOST", "localhost")
    monkeypatch.setattr(config, "DB_NAME", "etl_products")
    monkeypatch.setattr(config, "DB_USER", "etl_user")
    monkeypatch.setattr(config, "DB_PASSWORD", "password_prueba")

    config.validar_config_db()