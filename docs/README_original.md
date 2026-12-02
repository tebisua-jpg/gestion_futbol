# ⚽ Sistema de Gestión de Entrenamientos y Estadísticas para Equipos de Fútbol

API REST desarrollada con **FastAPI** para administrar un equipo de fútbol: jugadores, entrenamientos, asistencias, partidos y estadísticas por partido, con reportes de rendimiento individual y del equipo.

Proyecto universitario construido con **Python**, **FastAPI**, **Pydantic**, **Pytest** y persistencia en archivos **CSV**.

---

## 📑 Contenido

1. [Características](#-características)
2. [Estructura del proyecto](#-estructura-del-proyecto)
3. [Requisitos](#-requisitos)
4. [Instalación y ejecución en PyCharm](#-instalación-y-ejecución-en-pycharm)
5. [Instalación y ejecución desde la terminal](#-instalación-y-ejecución-desde-la-terminal)
6. [Documentación Swagger](#-documentación-swagger)
7. [Endpoints](#-endpoints)
8. [Modelos de datos y validaciones](#-modelos-de-datos-y-validaciones)
9. [Reglas de negocio](#-reglas-de-negocio)
10. [Reportes](#-reportes)
11. [Persistencia en CSV](#-persistencia-en-csv)
12. [Pruebas con Pytest](#-pruebas-con-pytest)
13. [Uso con GitHub](#-uso-con-github)
14. [Decisiones de diseño](#-decisiones-de-diseño)

---

## ✨ Características

- CRUD completo (`POST`, `GET`, `GET por id`, `PUT`, `DELETE`) para los 5 módulos.
- Validación de datos con **Pydantic v2** y mensajes de error **en español**.
- Persistencia en **CSV**: los archivos y la carpeta `datos/` se crean automáticamente.
- Reglas de integridad entre módulos (referencias válidas, duplicados, marcador coherente).
- **Borrado lógico** de jugadores (histórico con campo `estado`) y **búsqueda** por nombre y número de camiseta.
- Dos reportes: por jugador y del equipo.
- Documentación **Swagger** (`/docs`) y **ReDoc** (`/redoc`) con descripciones y ejemplos en español.
- Arquitectura en capas: **routers → servicios → repositorios**.
- Más de **80 pruebas automáticas** con Pytest.
- Integración continua con **GitHub Actions**.

---

## 🗂 Estructura del proyecto

```
gestion_futbol/
├── app/
│   ├── __init__.py
│   ├── main.py                    # Fábrica de la app, metadatos de Swagger
│   ├── config.py                  # Ruta de la carpeta de datos
│   ├── dependencias.py            # Inyección de dependencias (servicios)
│   ├── excepciones.py             # Errores propios (404, 409, 500)
│   ├── manejadores_errores.py     # Respuestas de error en español
│   ├── esquemas/                  # Modelos Pydantic (validaciones)
│   │   ├── jugador.py
│   │   ├── entrenamiento.py
│   │   ├── asistencia.py
│   │   ├── partido.py
│   │   ├── estadistica.py
│   │   ├── reportes.py
│   │   └── comunes.py
│   ├── repositorios/              # Persistencia
│   │   ├── repositorio_csv.py     # CRUD genérico sobre CSV
│   │   └── almacen.py             # Crea y agrupa los 5 CSV
│   ├── servicios/                 # Lógica de negocio
│   │   ├── base.py
│   │   ├── jugadores.py
│   │   ├── entrenamientos.py
│   │   ├── asistencias.py
│   │   ├── partidos.py
│   │   ├── estadisticas.py
│   │   └── reportes.py
│   └── routers/                   # Endpoints
│       ├── jugadores.py
│       ├── entrenamientos.py
│       ├── asistencias.py
│       ├── partidos.py
│       ├── estadisticas.py
│       ├── reportes.py
│       └── respuestas.py
├── datos/                         # Aquí se crean los CSV automáticamente
│   └── .gitkeep
├── pruebas/                       # Pruebas con Pytest
│   ├── conftest.py
│   ├── datos_prueba.py
│   ├── test_jugadores.py
│   ├── test_entrenamientos.py
│   ├── test_asistencias.py
│   ├── test_partidos.py
│   ├── test_estadisticas.py
│   ├── test_reportes.py
│   └── test_persistencia.py
├── docs/
│   └── modelo_datos.md            # Diagrama entidad-relación
├── scripts/
│   └── cargar_datos_ejemplo.py    # Carga datos de demostración
├── .github/
│   ├── workflows/ci.yml           # Pruebas automáticas en GitHub
│   └── PULL_REQUEST_TEMPLATE.md
├── ejecutar.py                    # Arranque rápido desde PyCharm
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📋 Requisitos

- **Python 3.10 o superior**
- **PyCharm** (Community o Professional) o cualquier editor
- **Git** (para subir el proyecto a GitHub)

Dependencias (`requirements.txt`): `fastapi`, `uvicorn`, `pydantic`, `pytest`, `httpx`.

---

## 🧰 Instalación y ejecución en PyCharm

1. **Descomprime** el proyecto y abre PyCharm.
2. Ve a **File → Open** y selecciona la carpeta `gestion_futbol`.
3. PyCharm ofrecerá crear un entorno virtual. Si no lo hace:
   **File → Settings → Project → Python Interpreter → Add Interpreter → Add Local Interpreter → Virtualenv Environment → New** (Python 3.10+).
4. Abre la **Terminal** de PyCharm (abajo) e instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
5. **Ejecutar la API:** clic derecho sobre `ejecutar.py` → **Run 'ejecutar'**.
6. Abre el navegador en <http://127.0.0.1:8000/docs>.
7. **Ejecutar las pruebas:** clic derecho sobre la carpeta `pruebas` → **Run 'pytest in pruebas'**.

> Si PyCharm no reconoce las pruebas como Pytest: **File → Settings → Tools → Python Integrated Tools → Default test runner → pytest**.

---

## 💻 Instalación y ejecución desde la terminal

```bash
# 1. Crear y activar el entorno virtual
python -m venv .venv
source .venv/bin/activate        # Linux / macOS
.venv\Scripts\activate           # Windows

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. (Opcional) Cargar datos de ejemplo
python scripts/cargar_datos_ejemplo.py

# 4. Iniciar el servidor
uvicorn app.main:app --reload

# 5. Ejecutar las pruebas
pytest
```

Para guardar los CSV en otra carpeta, define la variable de entorno `DIRECTORIO_DATOS`:

```bash
DIRECTORIO_DATOS=/ruta/otra_carpeta uvicorn app.main:app
```

---

## 📖 Documentación Swagger

Con el servidor iniciado:

| Documentación | URL |
|---|---|
| Swagger UI | <http://127.0.0.1:8000/docs> |
| ReDoc | <http://127.0.0.1:8000/redoc> |
| OpenAPI (JSON) | <http://127.0.0.1:8000/openapi.json> |

Los títulos, descripciones, parámetros, ejemplos y mensajes de error están en español. Los botones propios de la interfaz de Swagger UI (por ejemplo *Try it out* y *Execute*) vienen en inglés porque pertenecen a esa herramienta.

---

## 🔌 Endpoints

### Jugadores — `/jugadores`

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/jugadores` | Registrar un jugador |
| GET | `/jugadores` | Listar jugadores (filtros opcionales: `posicion`, `estado`) |
| GET | `/jugadores/{id}` | Obtener un jugador |
| PUT | `/jugadores/{id}` | Actualizar un jugador |
| GET | `/jugadores/buscar` | Buscar por `nombre` (parcial, sin tildes) y/o `numero_camiseta` |
| DELETE | `/jugadores/{id}` | Dar de baja (borrado lógico → `inactivo`). Con `?permanente=true` elimina definitivamente |

### Entrenamientos — `/entrenamientos`

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/entrenamientos` | Registrar un entrenamiento |
| GET | `/entrenamientos` | Listar entrenamientos |
| GET | `/entrenamientos/{id}` | Obtener un entrenamiento |
| PUT | `/entrenamientos/{id}` | Actualizar un entrenamiento |
| DELETE | `/entrenamientos/{id}` | Eliminar un entrenamiento |

### Asistencias — `/asistencias`

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/asistencias` | Registrar una asistencia |
| GET | `/asistencias` | Listar asistencias (filtros: `jugador_id`, `entrenamiento_id`) |
| GET | `/asistencias/{id}` | Obtener una asistencia |
| PUT | `/asistencias/{id}` | Actualizar una asistencia |
| DELETE | `/asistencias/{id}` | Eliminar una asistencia |

### Partidos — `/partidos`

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/partidos` | Registrar un partido |
| GET | `/partidos` | Listar partidos (filtros opcionales: `rival`, `competencia`) |
| GET | `/partidos/{id}` | Obtener un partido |
| PUT | `/partidos/{id}` | Actualizar un partido |
| DELETE | `/partidos/{id}` | Eliminar un partido |

### Estadísticas de partidos — `/estadisticas`

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/estadisticas` | Registrar la estadística de un jugador en un partido |
| GET | `/estadisticas` | Listar estadísticas (filtros: `jugador_id`, `partido_id`) |
| GET | `/estadisticas/{id}` | Obtener una estadística |
| PUT | `/estadisticas/{id}` | Actualizar una estadística |
| DELETE | `/estadisticas/{id}` | Eliminar una estadística |

### Reportes — `/reportes`

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/reportes/jugador/{id}` | Reporte individual de un jugador |
| GET | `/reportes/equipo` | Reporte general del equipo |

### General

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/` | Información de la API |
| GET | `/salud` | Estado del servicio |

**Códigos de respuesta:** `201` creado · `200` correcto · `204` eliminado · `400` falta un criterio de búsqueda · `404` no encontrado · `409` conflicto con una regla de negocio · `422` datos inválidos.

---

## 🧾 Modelos de datos y validaciones

### Jugador

| Campo | Tipo | Validación |
|---|---|---|
| `id` | entero | Asignado automáticamente |
| `nombre_completo` | texto | 3–100 caracteres, al menos nombre y apellido, solo letras |
| `edad` | entero | 14 a 50 |
| `posicion` | enum | `portero`, `defensa`, `mediocampista`, `delantero` |
| `numero_camiseta` | entero | 1 a 99, único en el plantel |
| `estatura` | decimal | 1.40 a 2.20 (metros) |
| `peso` | decimal | 40 a 130 (kg) |
| `foto` | texto (opcional) | URL http(s) o ruta a imagen (jpg, jpeg, png, webp, gif) |
| `estado` | enum | `activo` (por defecto), `lesionado`, `suspendido`, `inactivo` |

### Entrenamiento

| Campo | Tipo | Validación |
|---|---|---|
| `id` | entero | Automático |
| `fecha` | fecha | Formato `AAAA-MM-DD` |
| `tipo_entrenamiento` | enum | `fisico`, `tecnico`, `tactico`, `recuperacion`, `porteros`, `balon_parado` |
| `duracion_minutos` | entero | 15 a 240 |
| `descripcion` | texto | 5–500 caracteres |

### Asistencia

| Campo | Tipo | Validación |
|---|---|---|
| `id` | entero | Automático |
| `jugador_id` | entero | Debe existir el jugador |
| `entrenamiento_id` | entero | Debe existir el entrenamiento |
| `asistio` | booleano | `true` o `false` |

### Partido

| Campo | Tipo | Validación |
|---|---|---|
| `id` | entero | Automático |
| `rival` | texto | 2–80 caracteres |
| `competencia` | texto | 2–80 caracteres |
| `fecha` | fecha | Formato `AAAA-MM-DD` |
| `goles_favor` | entero | 0 a 30 |
| `goles_contra` | entero | 0 a 30 |

### Estadística de partido

| Campo | Tipo | Validación |
|---|---|---|
| `id` | entero | Automático |
| `jugador_id` | entero | Debe existir el jugador |
| `partido_id` | entero | Debe existir el partido |
| `minutos_jugados` | entero | 0 a 120 |
| `goles` | entero | 0 a 20 |
| `asistencias` | entero | 0 a 20 (asistencias de gol) |
| `remates` | entero | 0 a 50, no puede ser menor que los goles |
| `pases_completados` | entero | 0 a 500 |
| `tarjetas_amarillas` | entero | 0 a 2 |
| `tarjetas_rojas` | entero | 0 a 1 |

Ejemplo de error de validación (`422`):

```json
{
  "detalle": "La petición contiene datos inválidos.",
  "errores": [
    { "campo": "edad", "mensaje": "Debe ser mayor o igual a 14." },
    { "campo": "posicion", "mensaje": "Este campo es obligatorio." }
  ]
}
```

---

## 🔒 Reglas de negocio

- El **número de camiseta** no se puede repetir entre jugadores activos.
- Una **asistencia** exige que existan el jugador y el entrenamiento, y solo puede haber una por pareja jugador–entrenamiento.
- Una **estadística** exige que existan el jugador y el partido, y solo puede haber una por pareja jugador–partido.
- La **suma de goles de los jugadores** en un partido no puede superar los `goles_favor` del partido (también se verifica al editar el partido).
- Un jugador con **0 minutos** jugados no puede tener goles, asistencias, remates ni pases.
- **Histórico de jugadores (borrado lógico):** `DELETE /jugadores/{id}` no borra al jugador: lo pasa a `inactivo` y conserva sus asistencias y estadísticas. Se pueden consultar activos e inactivos con `GET /jugadores?estado=activo|inactivo`. Un jugador inactivo libera su número de camiseta, y no se puede reactivar si otro ya la tomó.
- **Eliminación definitiva:** `DELETE /jugadores/{id}?permanente=true` solo funciona si el jugador no tiene asistencias ni estadísticas (si no, responde `409`).
- **Integridad al eliminar:** no se puede borrar un entrenamiento con asistencias, ni un partido con estadísticas (respuesta `409`). Primero se eliminan los registros dependientes.

---

## 📊 Reportes

### `GET /reportes/jugador/{id}`

```json
{
  "jugador_id": 6,
  "nombre_completo": "Andrés Felipe Castro",
  "partidos_jugados": 3,
  "goles": 3,
  "asistencias": 1,
  "promedio_minutos": 81.67,
  "porcentaje_asistencia": 100.0,
  "entrenamientos_registrados": 3,
  "entrenamientos_asistidos": 3
}
```

| Campo | Cálculo |
|---|---|
| `partidos_jugados` | Estadísticas del jugador con más de 0 minutos |
| `goles` / `asistencias` | Suma de las estadísticas del jugador (`asistencias` = asistencias de gol) |
| `promedio_minutos` | Minutos totales ÷ partidos jugados (0 si no ha jugado) |
| `porcentaje_asistencia` | Entrenamientos asistidos ÷ entrenamientos registrados × 100 (asistencia a **entrenamientos**) |

### `GET /reportes/equipo`

```json
{
  "cantidad_jugadores": 6,
  "total_partidos": 3,
  "goles_totales": 6,
  "goles_contra_totales": 2,
  "asistencias_totales": 3,
  "porcentaje_asistencia_promedio": 83.33
}
```

| Campo | Cálculo |
|---|---|
| `goles_totales` | Suma de `goles_favor` de todos los partidos |
| `asistencias_totales` | Suma de las asistencias de gol de todas las estadísticas |
| `porcentaje_asistencia_promedio` | Promedio del porcentaje de asistencia a entrenamientos de cada jugador con asistencias registradas |

---

## 💾 Persistencia en CSV

Al iniciar la aplicación se crea la carpeta `datos/` y, si no existen, estos archivos con su fila de encabezados:

```
datos/jugadores.csv
datos/entrenamientos.csv
datos/asistencias.csv
datos/partidos.csv
datos/estadisticas.csv
```

- Los ids son autoincrementales y no se reutilizan mientras exista un registro con id mayor.
- La escritura es **atómica** (archivo temporal + reemplazo) para evitar archivos corruptos.
- Se usa un candado (`threading.RLock`) para evitar escrituras simultáneas.
- Los CSV se pueden abrir con Excel o cualquier editor. Están codificados en UTF-8.
- Los CSV generados no se suben a Git (ver `.gitignore`); la carpeta se conserva con `datos/.gitkeep`.

Para cargar datos de demostración:

```bash
python scripts/cargar_datos_ejemplo.py
```

---

## 🧪 Pruebas con Pytest

```bash
pytest                              # todas las pruebas
pytest pruebas/test_reportes.py     # un archivo
pytest -k "jugador"                 # por nombre
```

Las pruebas usan una **carpeta temporal** para los CSV, por lo que nunca modifican los datos reales.

| Archivo | Qué verifica |
|---|---|
| `test_jugadores.py` | CRUD, filtros, búsqueda, camiseta única, validaciones, borrado lógico y permanente |
| `test_entrenamientos.py` | CRUD, validaciones, integridad |
| `test_asistencias.py` | Referencias, duplicados, actualización y filtros |
| `test_partidos.py` | CRUD, filtros, validaciones, coherencia con las estadísticas |
| `test_estadisticas.py` | Referencias, rangos, goles vs. marcador, remates vs. goles |
| `test_reportes.py` | Cálculo de ambos reportes con datos conocidos y casos vacíos |
| `test_persistencia.py` | Creación automática de CSV, persistencia entre reinicios, repositorio |

---

## 🐙 Uso con GitHub

### 1. Crear el repositorio local y el primer commit

```bash
cd gestion_futbol
git init
git add .
git commit -m "feat: proyecto inicial de gestión de entrenamientos y estadísticas de fútbol"
git branch -M main
```

### 2. Crear el repositorio en GitHub y subir el código

1. En <https://github.com/new> crea un repositorio vacío (sin README ni `.gitignore`) llamado, por ejemplo, `gestion-futbol`.
2. Conecta y sube:
   ```bash
   git remote add origin https://github.com/TU_USUARIO/gestion-futbol.git
   git push -u origin main
   ```

También puedes hacerlo desde PyCharm: **Git → Create Git Repository…**, luego **Git → GitHub → Share Project on GitHub**.

### 3. Flujo de trabajo recomendado

```bash
git checkout -b feature/nombre-de-la-mejora
# ...cambios...
pytest
git add .
git commit -m "feat: descripción del cambio"
git push -u origin feature/nombre-de-la-mejora
```

Después abre un **Pull Request** hacia `main` en GitHub (se usará la plantilla de `.github/PULL_REQUEST_TEMPLATE.md`).

Convención de mensajes de commit sugerida: `feat:` (funcionalidad), `fix:` (corrección), `docs:` (documentación), `test:` (pruebas), `refactor:` (reestructuración).

### 4. Integración continua

El archivo `.github/workflows/ci.yml` ejecuta `pytest` automáticamente en cada `push` y `pull request` hacia `main`, con Python 3.10 y 3.12. El resultado aparece en la pestaña **Actions** de tu repositorio.

---

## 🧠 Decisiones de diseño

- **Arquitectura en capas.** Los routers solo reciben y responden; los servicios aplican las reglas de negocio; los repositorios leen y escriben CSV. Cambiar CSV por una base de datos solo afectaría a los repositorios.
- **Un repositorio CSV genérico** (`RepositorioCSV`) sirve a las cinco entidades, evitando código repetido.
- **Fábrica de aplicación** (`crear_app`): permite que las pruebas usen una carpeta de datos temporal.
- **`PUT` reemplaza el recurso completo**, por lo que se deben enviar todos los campos.
- **`DELETE` de jugadores es lógico** (devuelve el jugador con estado `inactivo`); los demás módulos eliminan con `204`.
- **Seguridad de los datos:** se conserva el histórico con borrado lógico y se bloquea la eliminación definitiva de registros con dependientes (`409`) en lugar de borrar en cascada y perder información sin aviso.

---

## 📄 Licencia y autoría

Proyecto académico con fines educativos.

- **Autor:** Andrés Esteban Suárez Montes (código 67001392)
- **Programa:** Ingeniería de Sistemas
- **Materia:** Desarrollo de Software
- **Universidad:** Universidad Católica de Colombia
