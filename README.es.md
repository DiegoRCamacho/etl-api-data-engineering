[🇬🇧 English](README.md) | [🇪🇸 Español](README.es.md)

# Ingeniería de Datos – Pipeline ETL desde API

## Descripción del proyecto

Este proyecto implementa un pipeline ETL (Extract, Transform, Load) utilizando Python.

Extrae datos de productos desde la API REST de DummyJSON, valida y transforma la información mediante Pandas y exporta los datos limpios a un archivo CSV.

El proyecto utiliza una arquitectura modular que separa las fases de extracción, transformación, carga, configuración y ejecución.

## Arquitectura

El pipeline sigue estos pasos:

1. **Extracción (Extract):** obtiene todos los productos disponibles en la API mediante paginación automática.
2. **Transformación (Transform):** selecciona las columnas relevantes y valida la calidad de los datos.
3. **Carga (Load):** exporta los datos limpios a CSV utilizando un archivo temporal y una sustitución final segura.
4. **Orquestación:** ejecuta todo el proceso desde un punto de entrada centralizado.

## Tecnologías utilizadas

- Python
- Pandas
- Requests
- REST APIs
- JSON
- Logging
- Git y GitHub

## Estructura del proyecto

```text
ETL_API/
│
├── config.py
├── extract.py
├── transform.py
├── load.py
├── main.py
├── ETL_API.ipynb
├── .gitignore
└── README.md
```

## Validaciones de calidad de datos

La fase de transformación incluye las siguientes comprobaciones:

- Detección de valores nulos.
- Detección de identificadores de producto duplicados.
- Detección de precios negativos.
- Detección de existencias negativas.

## Gestión de errores y fiabilidad

- Reintentos automáticos ante determinados errores HTTP.
- Tiempo límite para las solicitudes.
- Validación de las respuestas HTTP.
- Registro de eventos mediante logging.
- Validación del archivo temporal antes de sustituir el archivo final.

## Cómo ejecutar el proyecto

1. Clonar el repositorio:

```bash
git clone https://github.com/DiegoRCamacho/etl-api-data-engineering.git
```

2. Instalar las dependencias:

```bash
pip install pandas requests
```

3. Ejecutar el pipeline:

```bash
python main.py
```

El proceso genera `productos_limpios.csv` con los datos de productos transformados.

## Objetivos de aprendizaje

Este proyecto demuestra conocimientos prácticos en:

- Desarrollo de pipelines ETL.
- Extracción de datos desde APIs y paginación.
- Transformación de datos con Pandas.
- Validación de calidad de datos.
- Desarrollo modular con Python.
- Logging y gestión de errores.
- Control de versiones con Git y GitHub.

## Fuente de datos

[DummyJSON API](https://dummyjson.com/products)
