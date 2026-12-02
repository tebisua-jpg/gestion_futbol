# Gestión Fútbol

Aplicación web y API REST para gestionar jugadores, entrenamientos, asistencias, partidos y estadísticas. Adaptación del proyecto original al esquema de Parky Pets (ZIP del 26/11/2026).

## Inicio en PyCharm

Abrir esta carpeta como proyecto, seleccionar Python 3.14.5 (versión verificada localmente) y crear un entorno virtual. En la terminal:

```bash
pip install -r requirements.txt
python scripts/cargar_datos_ejemplo.py
python -m uvicorn main:app --reload
```

Interfaz: http://127.0.0.1:8000/web ; Swagger: http://127.0.0.1:8000/docs . Sin DATABASE_URL se usan CSV locales. Los datos de ejemplo son ficticios.

## Neon y Supabase

1. Crear una base PostgreSQL en Neon y copiar su cadena de conexión en DATABASE_URL de un archivo `.env` (copiar `.env.example`). No públicar credenciales.
2. Crear un proyecto Supabase y un bucket público `jugadores` para fotografías de demostración. Configurar SUPABASE_URL, SUPABASE_SERVICE_KEY y SUPABASE_BUCKET; establecer STORAGE_BACKEND=supabase. No usar fotos personales sin autorización.
3. Arrancar el servidor con la configuración remota activa. Cargar datos de ejemplo solamente en una base destinada a demostraciónes. Las tablas se crean al iniciar. No se migran automáticamente CSV existentes.
4. Comprobar creación, edición, búsqueda, carga y visualización de fotografías, y persistencia tras reiniciar.

## Arquitectura

```mermaid
flowchart TD
    HTML[Jinja2 / Bulma / JavaScript] --> R[FastAPI routers]
    API[Swagger / cliente REST] --> R
    R --> S[Servicios y validaciónes Pydantic]
    S --> A[Almacen]
    A --> DB[SQLModel / PostgreSQL Neon]
    A --> CSV[CSV local]
    R --> I[Image storage / Supabase]
```

```mermaid
classDiagram
    JugadorDB "1" -- "0..*" AsistenciaDB
    EntrenamientoDB "1" -- "0..*" AsistenciaDB
    JugadorDB "1" -- "0..*" EstadisticaDB
    PartidoDB "1" -- "0..*" EstadisticaDB
```

Asistencia y Estadistica materializan relaciones N:M con atributos propios. Los servicios originales conservan las reglas de dorsales, bajas lógicas, integridad referencial y coherencia deportiva. `models/` contiene esquemas y tablas, `enums/` enumeraciones, `data/csv/` y `data/db/operations/` persistencia, `routers/` API y HTML, `templates/` y `static/` interfaz. `app/` mantiene configuración y compatibilidad con las pruebas originales.

## Endpoints

Cada módulo `/jugadores`, `/entrenamientos`, `/asistencias`, `/partidos`, `/estadisticas` ofrece GET y POST en colección y GET, PUT, DELETE por id. `/jugadores/buscar` busca por nombre o dorsal. `/reportes/equipo` y `/reportes/jugador/{id}` calculan indicadores. `/multimedia/jugadores` acepta multipart con campo file. `/web` y `/web/{modulo}` muestran HTML. `/salud` comprueba disponibilidad del proceso. Consultar Swagger para parámetros y esquemas.

## Pruebas y despliegue

`python -m pytest -q` ejecuta las pruebas originales en CSV aislados y pruebas HTML y multimedia local. El archivo `test_main.http` permite consultas desde PyCharm. `render.yaml` propone despliegue en Render: subir a un repositorio GitHub propio, conectar el repositorio, configurar secretos y verificar URL pública y latencias. La aplicación no incluye autenticación: usar únicamente datos ficticios en una demostración pública; no exponer datos reales ni mantener el servicio abierto sin controles de acceso.

## Estado de esta entrega

Versión del sistema: **1.0.0**.

### Funcionalidades verificadas

- API REST desarrollada con FastAPI.
- Validaciones de entrada mediante Pydantic.
- Persistencia local mediante archivos CSV.
- Persistencia relacional mediante SQLModel.
- Conexión real con PostgreSQL en Neon.
- Claves primarias, claves foráneas y restricciones de unicidad.
- Almacenamiento de fotografías mediante Supabase.
- Interfaz web con Jinja2, Bulma y JavaScript.
- Dashboard con indicadores deportivos.
- Gestión de jugadores, entrenamientos, asistencias,
  partidos y estadisticas.
- Búsqueda y filtros de registros.
- Reportes generales e individuales.
- Diseño adaptable e impresión de reportes implementados.
- Documentación interactiva mediante Swagger.

### Resultados de las pruebas

| Módulo | Pruebas superadas |
|---|---:|
| Jugadores | 31 |
| Entrenamientos | 8 |
| Asistencias | 7 |
| Partidos | 8 |
| Estadísticas | 13 |
| Persistencia CSV | 8 |
| Persistencia SQL | 12 |
| Reportes | 6 |
| Interfaz web | 8 |
| **Total** | **101** |

Resultado local verificado:

- 101 pruebas superadas.
- 0 pruebas fallidas.
- 1 advertencia de compatibilidad de Starlette.
- Tiempo de ejecución: 6.38 segundos.
- Python 3.14.5.

Las pruebas SQL utilizan SQLite temporal y no modifican
la base de datos de Neon.

La conexión real con PostgreSQL y sus restricciones
relacionales se verificaron mediante consultas de solo lectura.

### Ejecutar las pruebas

```bash
python -m pytest -q --tb=short
```

### Rutas principales de la interfaz

| Ruta | Funcionalidad |
|---|---|
| `/web` | Dashboard principal |
| `/web/jugadores` | Gestión de jugadores |
| `/web/entrenamientos` | Gestión de entrenamientos |
| `/web/asistencias` | Control de asistencia |
| `/web/partidos` | Gestión de partidos |
| `/web/estadisticas` | Estadísticas deportivas |
| `/web/reportes/resumen` | Reportes e impresión |
| `/docs` | Documentación Swagger |
| `/redoc` | Documentación ReDoc |
| `/salud` | Estado del servicio |

### Seguridad

- Las credenciales se configuran mediante variables de entorno.
- El archivo `.env` no debe incluirse en Git.
- `.env.example` sirve como plantilla de configuración.
- Las claves privadas de Supabase se utilizan en el servidor.
- Las pruebas automatizadas utilizan almacenamiento aislado.
- El sistema no incorpora autenticación ni autorización.
- Una demostración pública debe utilizar datos ficticios.
- No deben públicarse fotografías personales sin autorización.

### Verificaciones pendientes

- Pruebas de escritura sobre PostgreSQL aislado.
- Ejecución de GitHub Actions en el repositorio remoto.
- Despliegue y validación pública en Render.
- Comprobación visual en dispositivos móviles.
- Validacion de la impresión de reportes.
- Revisión final de los requisitos académicos.

La documentación original se conserva en
`docs/README_original.md`.
