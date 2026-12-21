[🇬🇧 English](README.md) | [🇪🇸 Español](README.es.md)

# API Data Engineering – Pipeline ETL

## Descripción del proyecto

Este proyecto implementa un pipeline ETL (Extracción, Transformación y Carga) completo utilizando Python.

Extrae datos de productos desde la API REST de DummyJSON, valida y transforma los datos mediante Pandas y exporta el conjunto de datos limpio a un archivo CSV.

El proyecto sigue una arquitectura modular e incorpora pruebas automatizadas, gestión de errores, mecanismos de reintentos, logging y gestión de dependencias.

## Arquitectura

```text
API REST (DummyJSON)
        |
        v
    Extracción
        |
        v
  Transformación
        |
        v
Validación de datos
        |
        v
      Carga
        |
        v
   Archivo CSV
```

1. **Extracción:** Recuperación de todos los productos mediante paginación.
2. **Transformación:** Selección de columnas relevantes y validación de la calidad de los datos.
3. **Carga:** Exportación mediante un archivo temporal y reemplazo atómico.
4. **Orquestación:** Ejecución del pipeline completo desde un punto de entrada central.

## Tecnologías utilizadas

- Python 3.14
- Pandas
- Requests
- urllib3
- APIs REST
- JSON
- Pytest
- Jupyter Notebook
- Logging
- Entornos virtuales de Python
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
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
├── README.md
├── README.es.md
│
└── tests/
    ├── test_extract.py
    ├── test_transform.py
    ├── test_load.py
    └── test_integration.py
```

## Validaciones de calidad de datos

La etapa de transformación incluye las siguientes validaciones:

- Valores nulos.
- Identificadores de productos duplicados.
- Precios negativos.
- Cantidades de stock negativas.
- Selección de las columnas requeridas.

## Gestión de errores y fiabilidad

- Reintentos automáticos ante determinados errores HTTP.
- Espera progresiva entre reintentos.
- Límites de tiempo en las peticiones.
- Validación de respuestas HTTP.
- Registro de eventos durante todo el pipeline.
- Validación del archivo temporal antes del reemplazo definitivo.
- Limpieza automática de archivos temporales.

## Instalación

### Requisitos

- Python 3.14
- Git

### Clonar el repositorio

```bash
git clone https://github.com/DiegoRCamacho/etl-api-data-engineering.git
cd etl-api-data-engineering
```

### Crear un entorno virtual

```bash
python -m venv .venv
```

Activar el entorno en Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source .venv/bin/activate
```

### Instalar dependencias de producción

```bash
python -m pip install -r requirements.txt
```

### Instalar dependencias de desarrollo

```bash
python -m pip install -r requirements-dev.txt
```

## Ejecutar el pipeline ETL

```bash
python main.py
```

El pipeline genera el archivo `productos_limpios.csv` con los datos transformados.

El archivo contiene las siguientes columnas:

- id
- title
- category
- price
- rating
- stock

## Pruebas automatizadas

Instalar las dependencias de desarrollo antes de ejecutar las pruebas.

```bash
python -m pytest -v
```

### Distribución de las pruebas

| Componente | Tests |
|------------|------:|
| Extracción | 4 |
| Transformación | 6 |
| Carga | 2 |
| Integración | 2 |
| Total | 14 |

Último resultado verificado:

```text
14 passed
```

Las pruebas automatizadas comprueban:

- Extracción de datos y paginación.
- Gestión de errores HTTP.
- Configuración de reintentos.
- Recuperación ante fallos HTTP.
- Transformación de datos.
- Validación de calidad de datos.
- Creación y verificación del contenido del CSV.
- Limpieza de archivos temporales.
- Integración completa del pipeline.

Los tests unitarios utilizan mocking para simular dependencias externas.

Los tests de integración utilizan un servidor HTTP local controlado para verificar peticiones HTTP reales y el funcionamiento de los reintentos sin depender de la disponibilidad de APIs externas.

## Gestión de dependencias

El proyecto separa las dependencias de producción y desarrollo:

- `requirements.txt`: ejecución del pipeline.
- `requirements-dev.txt`: pruebas y desarrollo con notebooks.

Las versiones de las dependencias directas están fijadas para mejorar la reproducibilidad.

Validar las dependencias instaladas:

```bash
python -m pip check
```

Último resultado verificado:

```text
No broken requirements found.
```

## Competencias técnicas demostradas

- Desarrollo de pipelines ETL.
- Integración con APIs REST.
- Extracción automatizada y paginación.
- Transformación de datos con Pandas.
- Validación de calidad de datos.
- Desarrollo modular en Python.
- Gestión de excepciones y logging.
- Mecanismos de reintentos HTTP.
- Tests unitarios y de integración.
- Mocking y monkeypatching.
- Gestión de dependencias.
- Configuración de entornos virtuales.
- Control de versiones con Git y GitHub.

## Hoja de ruta del proyecto

- [x] Extracción desde API y paginación
- [x] Transformación y validación de datos
- [x] Carga segura en CSV
- [x] Logging y gestión de errores
- [x] Tests unitarios y de integración
- [x] Gestión de dependencias
- [ ] Integración con PostgreSQL
- [ ] Modelado de datos
- [ ] Contenedores con Docker
- [ ] CI/CD con GitHub Actions
- [ ] Orquestación con Apache Airflow
- [ ] Despliegue en AWS

## Fuente de datos

[DummyJSON API](https://dummyjson.com/products)