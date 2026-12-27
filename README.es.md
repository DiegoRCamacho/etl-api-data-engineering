# Proyecto Data Engineering - ETL desde API

[English](README.md) | [Español](README.es.md)

[![CI](https://github.com/DiegoRCamacho/etl-api-data-engineering/actions/workflows/ci.yaml/badge.svg?branch=main)](https://github.com/DiegoRCamacho/etl-api-data-engineering/actions/workflows/ci.yaml)

## Descripción

Pipeline ETL desarrollado en Python que extrae productos
desde una API REST, valida y transforma los datos y los
carga en archivos CSV y PostgreSQL.

El proyecto demuestra habilidades prácticas de Data
Engineering, incluyendo calidad de datos, testing
automatizado, seguridad y gestión de transacciones.

## Arquitectura

```mermaid
flowchart TD
    A[API REST - DummyJSON] --> B[Extracción]
    B --> C[Transformación y validación]
    C --> D[Carga atómica CSV]
    D --> E{PostgreSQL habilitado?}
    E -->|Sí| F[UPSERT PostgreSQL]
    E -->|No| G[Fin]
    F --> G
```

## Funcionalidades

- Extracción desde API REST con paginación.
- Reintentos HTTP y tiempos máximos de espera.
- Transformación mediante Pandas.
- Validación de calidad de datos.
- Escritura atómica de archivos CSV.
- Integración con PostgreSQL mediante Psycopg 3.
- Operaciones UPSERT masivas.
- Carga idempotente en base de datos.
- Rollback automático de transacciones.
- Principio de mínimo privilegio.
- Gestión externa de credenciales.
- Logging estructurado.
- Interfaz de terminal mediante argparse.
- Tests unitarios y de integración.

## Tecnologías

| Tecnología | Finalidad |
|---|---|
| Python | Desarrollo del pipeline |
| Pandas | Transformación de datos |
| Requests | Extracción desde API REST |
| PostgreSQL | Almacenamiento relacional |
| Psycopg 3 | Conexión a base de datos |
| python-dotenv | Configuración del entorno |
| Pytest | Testing automatizado |
| Git y GitHub | Control de versiones |

## Estructura del proyecto

```text
ETL_API/
├── config.py
├── extract.py
├── transform.py
├── load.py
├── load_db.py
├── main.py
├── ETL_API.ipynb
├── sql/
│   └── schema.sql
├── tests/
│   ├── test_config.py
│   ├── test_extract.py
│   ├── test_transform.py
│   ├── test_load.py
│   ├── test_load_db.py
│   ├── test_integration.py
│   └── test_integration_db.py
├── .env.example
├── .env.test.example
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
├── README.md
└── README.es.md
```

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/DiegoRCamacho/etl-api-data-engineering.git
cd etl-api-data-engineering
```

Crear el entorno virtual:

```bash
python -m venv .venv
```

Activarlo en Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source .venv/bin/activate
```

Instalar dependencias:

```bash
python -m pip install -r requirements-dev.txt
```

## Configuración de PostgreSQL

PostgreSQL es opcional para la ejecución exclusiva en CSV.

Crear la base de datos y el usuario como administrador:

```sql
CREATE DATABASE etl_products;
CREATE ROLE etl_user WITH LOGIN;
```

Establecer la contraseña desde psql:

```text
\password etl_user
```

Inicializar la estructura:

```bash
psql -h localhost -U postgres -d etl_products -v ON_ERROR_STOP=1 -f sql/schema.sql
```

Conectarse a etl_products como administrador y asignar
los permisos necesarios:

```sql
GRANT CONNECT ON DATABASE etl_products TO etl_user;
GRANT USAGE ON SCHEMA public TO etl_user;
GRANT SELECT, INSERT, UPDATE
ON TABLE public.products TO etl_user;
```

Copiar `.env.example` a `.env` y configurar las
credenciales correspondientes.

No publicar credenciales reales en GitHub.

## Ejecución

Carga exclusiva en CSV:

```bash
python main.py
```

Carga en CSV y PostgreSQL:

```bash
python main.py --cargar-db
```

Consultar las opciones disponibles:

```bash
python main.py --help
```

## Calidad de datos

El pipeline comprueba:

- Valores nulos.
- Identificadores duplicados.
- Precios negativos.
- Cantidades de stock negativas.

PostgreSQL añade una segunda capa de validación mediante
claves primarias, NOT NULL y restricciones CHECK.

## Carga en base de datos

Se utilizan operaciones UPSERT masivas mediante
ON CONFLICT DO UPDATE.

La condición IS DISTINCT FROM evita actualizaciones
innecesarias cuando los datos no han cambiado.

La carga en PostgreSQL se realiza dentro de una única
transacción. Si se produce un error, se ejecuta un
rollback automático.

La base de datos almacena el estado más reciente de
los productos. Actualmente no se mantienen históricos
ni se sincronizan las eliminaciones del origen.

Las cargas CSV y PostgreSQL son independientes y no
constituyen una única transacción distribuida.

## Testing automatizado

Ejecutar los tests:

```bash
python -m pytest -v
```

| Categoría | Tests |
|---|---:|
| Configuración | 2 |
| Extracción API | 4 |
| Transformación | 6 |
| Carga CSV | 2 |
| Carga PostgreSQL | 3 |
| Integración API y CSV | 2 |
| Integración PostgreSQL | 5 |
| Total | 24 |

Los tests de integración de PostgreSQL requieren una
base de datos independiente llamada etl_products_test
y un usuario dedicado llamado etl_test_user.

Crear ambos siguiendo el mismo procedimiento de
inicialización que para la base de datos principal.

Asignar permisos SELECT, INSERT, UPDATE y TRUNCATE
sobre la tabla de pruebas, además de CONNECT sobre
la base de datos y USAGE sobre el esquema.

Copiar `.env.test.example` a `.env.test` y configurar
las credenciales de pruebas.

Los tests comprueban la identidad de la base de datos
y del usuario antes de vaciar la tabla de pruebas.

Si no existe `.env.test`, los tests de integración
con PostgreSQL se omiten.

## Resultados verificados

- 194 productos extraídos desde la API.
- 6 columnas validadas.
- 194 identificadores únicos.
- Reconciliación entre CSV y PostgreSQL completada.
- Cero filas modificadas al repetir cargas idénticas.
- 24 tests automatizados superados localmente.

Probado en Windows con Python 3.14 y PostgreSQL 17.

## Docker y Docker Compose

El proyecto permite la ejecución mediante contenedores Docker,
proporcionando un entorno reproducible sin necesidad de instalar
Python o PostgreSQL localmente.

### Arquitectura

```text
API REST (DummyJSON)
        |
        v
Contenedor Python ETL
        |
        +----> CSV (Bind Mount)
        |
        v
Contenedor PostgreSQL
        |
        v
Volumen persistente Docker
```

### Requisitos

- Docker
- Docker Compose
- Docker Desktop en ejecución en Windows

### Configuración del entorno

Copiar las plantillas mediante PowerShell:

```powershell
Copy-Item .env.docker.example .env.docker
Copy-Item .env.etl.docker.example .env.etl.docker
```

Configurar la contraseña del administrador de PostgreSQL
y la contraseña del usuario ETL.

ETL_DB_PASSWORD de .env.docker debe coincidir con
DB_PASSWORD de .env.etl.docker.

Las credenciales reales nunca deben publicarse en GitHub.

### Ejecutar el pipeline

```bash
docker compose up --build -d
```

Docker Compose realiza automáticamente las siguientes tareas:

- Construcción de la imagen Python.
- Creación de la red interna.
- Creación del volumen persistente.
- Inicialización de PostgreSQL en el primer arranque.
- Creación del esquema de la base de datos.
- Creación del usuario ETL con permisos restringidos.
- Comprobación de disponibilidad mediante healthcheck.
- Ejecución del pipeline ETL.
- Exportación de los datos a CSV y PostgreSQL.

### Monitorización

```bash
docker compose ps -a
docker compose logs db
docker compose logs etl
```

### Verificación de la base de datos

```bash
docker compose exec db psql -U postgres -d etl_products_docker -c "SELECT COUNT(*) FROM products;"
```

### Detener la infraestructura

```bash
docker compose down
```

El volumen conserva los datos después de eliminar
los contenedores.

No utilizar la opción -v salvo que se quiera eliminar
intencionadamente el volumen persistente.

### Resultados de validación

- 194 productos extraídos y cargados correctamente.
- 6 columnas validadas.
- Inicialización automática de la base de datos y usuario.
- Comunicación correcta entre contenedores.
- Persistencia tras reconstruir los contenedores.
- Cero actualizaciones innecesarias al repetir el pipeline
  con datos de origen idénticos.
- 24 tests automatizados superados en el entorno local Python.

### Limitaciones

- Los scripts de inicialización solo se ejecutan cuando
  el volumen está vacío.
- Cambiar las contraseñas en los archivos de entorno no
  modifica automáticamente las credenciales existentes.
- Los archivos de entorno están destinados al desarrollo local.
- Un despliegue en producción requiere medidas adicionales
  de seguridad y gestión de secretos.

## Integración continua (CI)

El proyecto utiliza GitHub Actions para validar automáticamente la calidad del código y la construcción de la aplicación con cada push a `main` y cada pull request dirigida a `main`.

### Workflow automatizado

- Configuración del entorno Python 3.14.
- Instalación y caché de dependencias.
- Comprobación de consistencia de dependencias.
- Contenedor de servicio PostgreSQL 17.
- Inicialización automática de la base de datos de pruebas y usuario con permisos restringidos.
- Ejecución de 24 tests unitarios y de integración.
- Validación de la construcción de la imagen Docker.
- Smoke test de arranque del contenedor Docker.
- Permisos restringidos del token de GitHub.

### Pruebas de regresión

El workflow de CI se ha validado introduciendo deliberadamente un fallo en la validación de precios negativos dentro de una rama independiente.

GitHub Actions detectó el test fallido. Tras restaurar la validación, el workflow se ejecutó correctamente y los cambios se incorporaron a `main` mediante una pull request.

### Seguridad y reproducibilidad

El workflow utiliza credenciales temporales de PostgreSQL exclusivamente para pruebas. Las credenciales de producción no se almacenan en el repositorio.

El smoke test verifica el arranque de la aplicación sin depender de la disponibilidad de la API externa.

El despliegue continuo (CD) está previsto para una futura implementación de infraestructura cloud.

## Próximas mejoras

- CI/CD mediante GitHub Actions.
- Orquestación con Apache Airflow.
- Despliegue en AWS.
- Modelado de Data Warehouse.

## Autor

Diego Camacho

Ingeniero Mecánico en transición hacia Data Engineering,
con experiencia profesional en producción industrial,
sistemas ERP y mejora de procesos.
