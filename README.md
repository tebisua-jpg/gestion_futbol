# ⚽ Gestión Fútbol

**Sistema de Gestión de Entrenamientos y Estadísticas de Fútbol**

**usuario:admin, contraseña:123456789101112

![Python](https://img.shields.io/badge/Python-3.14.5-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-REST-009688) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Neon-blue) ![Supabase](https://img.shields.io/badge/Supabase-Storage-green) ![Tests](https://img.shields.io/badge/Tests-109_passed-brightgreen) ![CI](https://github.com/tebisua-jpg/gestion_futbol/actions/workflows/ci.yml/badge.svg)

## 1. Información académica

| Campo | Información |
|---|---|
| Universidad | Universidad Católica de Colombia |
| Programa | Ingeniería de Sistemas |
| Asignatura | Arquitectura de Software |
| Autor | Andrés Esteban Suárez Montes |
| Docente | Sergio Iván Galvis Motoa |
| Versión | 1.0.0 |
| Año | 2026 |

## 2. Enlaces

- [Aplicación web](https://gestion-futbol-czm0.onrender.com/web)
- [Swagger](https://gestion-futbol-czm0.onrender.com/docs)
- [ReDoc](https://gestion-futbol-czm0.onrender.com/redoc)
- [OpenAPI](https://gestion-futbol-czm0.onrender.com/openapi.json)
- [Estado del servicio](https://gestion-futbol-czm0.onrender.com/salud)
- [Repositorio](https://github.com/tebisua-jpg/gestion_futbol)
- [GitHub Actions](https://github.com/tebisua-jpg/gestion_futbol/actions)

El acceso requiere credenciales autorizadas, suministradas por separado. Render puede tardar en iniciar tras un periodo de inactividad.

## 3. Problemática, solución y objetivos

La administración manual de información deportiva dificulta el seguimiento de asistencias, resultados y rendimiento, y puede producir duplicidades. Gestión Fútbol centraliza estos registros mediante una aplicación web y una API REST.

**Objetivo general:** desarrollar un sistema modular para gestionar información deportiva aplicando principios de arquitectura de software.

**Objetivos específicos:** implementar operaciones CRUD, validar datos, relacionar jugadores con entrenamientos y partidos, generar indicadores, proteger fotografías, automatizar pruebas y desplegar el sistema en la nube.

**Abstract:** Football Management System is a modular web application for managing players, training sessions, attendance, matches and individual performance. It combines a REST API, relational persistence, private image storage and automated testing.

## 4. Requisitos funcionales y módulos

| ID | Módulo | Funcionalidad |
|---|---|---|
| RF01 | Inicio | Dashboard e indicadores deportivos |
| RF02 | Jugadores | Crear, consultar, buscar, filtrar, editar y dar de baja |
| RF03 | Multimedia | Cargar y consultar fotografías |
| RF04 | Entrenamientos | Gestionar fecha, tipo, duración y descripción |
| RF05 | Asistencias | Registrar participación y consultar ausencias |
| RF06 | Partidos | Gestionar rivales, competición y resultados |
| RF07 | Estadísticas | Registrar rendimiento por jugador y partido |
| RF08 | Reportes | Consultar indicadores generales e individuales e imprimir |
| RF09 | Seguridad | Autenticar solicitudes |
| RF10 | API | Consultar documentación y probar operaciones |

## 5. Requisitos no funcionales

| Atributo | Decisión de diseño |
|---|---|
| Mantenibilidad | Separación por capas y módulos |
| Seguridad | HTTP Basic, HTTPS, secretos externos al código |
| Integridad | Pydantic, llaves foráneas y restricciones únicas |
| Usabilidad | Formularios, filtros e indicadores con Bulma |
| Portabilidad | Python, CSV local y PostgreSQL |
| Testabilidad | Pytest y almacenamiento aislado |
| Interoperabilidad | HTTP, JSON y OpenAPI |
| Disponibilidad | Render y comprobación de salud |

No se afirma una certificación de seguridad, rendimiento o disponibilidad.

## 6. Tecnologías

| Tecnología | Responsabilidad |
|---|---|
| Python, FastAPI, Uvicorn | Backend y servidor ASGI |
| Pydantic | Validación y esquemas |
| SQLModel, SQLAlchemy, Psycopg | Persistencia SQL |
| PostgreSQL / Neon | Base de datos en producción |
| CSV / SQLite | Alternativa local / pruebas SQL |
| Supabase | Almacenamiento privado de fotografías |
| Pillow | Validación de imágenes |
| HTML, CSS, JavaScript, Bulma, Jinja2 | Interfaz web |
| Pytest, HTTPX | Pruebas |
| Git, GitHub, GitHub Actions | Versionamiento e integración continua |
| Render | Despliegue |
| Swagger, ReDoc | Documentación API |

## 7. Arquitectura y patrones

Monolito modular organizado por capas: presentación, API, servicios de negocio y persistencia. Los repositorios abstraen el acceso a datos. La separación de responsabilidades facilita mantenimiento y pruebas; no se trata de microservicios.

```mermaid
flowchart TD
 U[Usuario] --> F[HTML Jinja2 Bulma JavaScript]
 F --> R[FastAPI routers]
 SW[Swagger] --> R
 R --> S[Servicios y validaciones]
 S --> A[Almacen]
 A --> DB[Repositorio SQLModel]
 A --> C[Repositorio CSV]
 DB --> N[(Neon PostgreSQL)]
 R --> I[Image storage]
 I --> P[(Supabase privado)]
```

| Patrón | Aplicación |
|---|---|
| Repository | Operaciones de persistencia reutilizables |
| Service Layer | Reglas de negocio e indicadores |
| Arquitectura por capas | Separación de interfaz, lógica y datos |
| Modularidad | Routers y modelos por dominio |

## 8. Modelo C4 (vistas conceptuales)

### Nivel 1 — Contexto

```mermaid
flowchart LR
 U[Administrador deportivo] -->|HTTPS| S[Gestión Fútbol]
 S --> N[(Neon)]
 S --> P[(Supabase)]
```

### Nivel 2 — Contenedores

```mermaid
flowchart LR
 U[Navegador] -->|HTTPS HTML JSON| A[Aplicación FastAPI en Render]
 A -->|SQL| N[(PostgreSQL Neon)]
 A -->|API Storage| P[(Supabase privado)]
```

### Nivel 3 — Componentes

```mermaid
flowchart TD
 M[Middleware HTTP Basic] --> R[Routers]
 R --> W[Web y plantillas]
 R --> S[Servicios deportivos]
 R --> I[Multimedia]
 S --> V[Modelos y validaciones]
 S --> A[Almacen]
 A --> D[Repositorio DB]
 A --> C[Repositorio CSV]
 D --> N[(Neon)]
 I --> P[(Supabase)]
```

### Nivel 4 — Código

```mermaid
classDiagram
 class RepositorioDB {
  +listar()
  +obtener(id)
  +crear(datos)
  +actualizar(id, datos)
  +eliminar(id)
 }
 class AlmacenDB
 class ServicioReportes {
  +reporte_equipo()
  +reporte_jugador(id)
 }
 AlmacenDB --> RepositorioDB
 ServicioReportes --> AlmacenDB : acceso conceptual
```

## 9. Modelo entidad-relación

```mermaid
erDiagram
 JUGADORES ||--o{ ASISTENCIAS : registra
 ENTRENAMIENTOS ||--o{ ASISTENCIAS : contiene
 JUGADORES ||--o{ ESTADISTICAS : genera
 PARTIDOS ||--o{ ESTADISTICAS : contiene
 JUGADORES {
  int id PK
  string nombre_completo
  int edad
  string posicion
  int numero_camiseta
  float estatura
  float peso
  string foto
  string estado
 }
 ENTRENAMIENTOS {
  int id PK
  date fecha
  string tipo_entrenamiento
  int duracion_minutos
  string descripcion
 }
 ASISTENCIAS {
  int id PK
  int jugador_id FK
  int entrenamiento_id FK
  boolean asistio
 }
 PARTIDOS {
  int id PK
  string rival
  string competencia
  date fecha
  int goles_favor
  int goles_contra
 }
 ESTADISTICAS {
  int id PK
  int jugador_id FK
  int partido_id FK
  int minutos_jugados
  int goles
  int asistencias
  int remates
  int pases_completados
  int tarjetas_amarillas
  int tarjetas_rojas
 }
```

## 10. Diccionario de datos (tipos lógicos)

### jugadores

| Campo | Tipo | Descripción |
|---|---|---|
| id | int | PK |
| nombre_completo | str | Nombre |
| edad | int | Años |
| posicion | str | Posición |
| numero_camiseta | int | Dorsal |
| estatura | float | Metros |
| peso | float | Kilogramos |
| foto | str opcional | Ruta de imagen |
| estado | str | Activo o inactivo |

### entrenamientos

| Campo | Tipo | Descripción |
|---|---|---|
| id | int | PK |
| fecha | date | Fecha |
| tipo_entrenamiento | str | Tipo |
| duracion_minutos | int | Minutos |
| descripcion | str | Actividad |

### asistencias

| Campo | Tipo | Descripción |
|---|---|---|
| id | int | PK |
| jugador_id | int | FK jugadores |
| entrenamiento_id | int | FK entrenamientos |
| asistio | bool | Participación |

### partidos

| Campo | Tipo | Descripción |
|---|---|---|
| id | int | PK |
| rival | str | Equipo contrario |
| competencia | str | Competición |
| fecha | date | Fecha |
| goles_favor | int | Goles anotados |
| goles_contra | int | Goles recibidos |

### estadisticas

| Campo | Tipo | Descripción |
|---|---|---|
| id | int | PK |
| jugador_id | int | FK jugadores |
| partido_id | int | FK partidos |
| minutos_jugados | int | Participación |
| goles | int | Goles |
| asistencias | int | Asistencias de gol |
| remates | int | Remates |
| pases_completados | int | Pases exitosos |
| tarjetas_amarillas | int | Amonestaciones |
| tarjetas_rojas | int | Expulsiones |

## 11. Reglas de negocio

- Dorsal único entre jugadores activos; baja lógica de jugadores.
- Edad de 14 a 50 años, dorsal de 1 a 99, estatura de 1.4 a 2.2 m y peso de 40 a 130 kg.
- Entrenamientos de 15 a 240 minutos.
- Una asistencia por jugador y entrenamiento; una estadística por jugador y partido.
- Integridad referencial: cinco llaves primarias, cuatro foráneas y dos restricciones únicas compuestas.
- Los remates no pueden ser inferiores a los goles.
- Fotografías JPEG, PNG o WEBP, máximo 5 MB.

## 12. Endpoints

### Operaciones deportivas

| Método | Ruta | Operación |
|---|---|---|
| GET | `/jugadores` | Listar |
| POST | `/jugadores` | Crear |
| GET | `/jugadores/{id}` | Consultar |
| PUT | `/jugadores/{id}` | Actualizar |
| DELETE | `/jugadores/{id}` | Dar de baja |
| GET | `/entrenamientos` | Listar |
| POST | `/entrenamientos` | Crear |
| GET | `/entrenamientos/{id}` | Consultar |
| PUT | `/entrenamientos/{id}` | Actualizar |
| DELETE | `/entrenamientos/{id}` | Eliminar según reglas |
| GET | `/asistencias` | Listar |
| POST | `/asistencias` | Crear |
| GET | `/asistencias/{id}` | Consultar |
| PUT | `/asistencias/{id}` | Actualizar |
| DELETE | `/asistencias/{id}` | Eliminar según reglas |
| GET | `/partidos` | Listar |
| POST | `/partidos` | Crear |
| GET | `/partidos/{id}` | Consultar |
| PUT | `/partidos/{id}` | Actualizar |
| DELETE | `/partidos/{id}` | Eliminar según reglas |
| GET | `/estadisticas` | Listar |
| POST | `/estadisticas` | Crear |
| GET | `/estadisticas/{id}` | Consultar |
| PUT | `/estadisticas/{id}` | Actualizar |
| DELETE | `/estadisticas/{id}` | Eliminar según reglas |
| GET | `/jugadores/buscar` | Buscar por nombre o dorsal |

### Reportes, multimedia y rutas generales

| Método | Ruta | Función |
|---|---|---|
| GET | `/reportes/equipo` | Indicadores del equipo |
| GET | `/reportes/jugador/{id}` | Rendimiento individual |
| POST | `/multimedia/jugadores` | Cargar imagen, multipart con campo file |
| GET | `/multimedia/fotos/{nombre}` | Consultar fotografía protegida |
| GET | `/` | Información general API |
| GET | `/salud` | Salud del servicio |
| GET | `/docs` | Swagger |
| GET | `/redoc` | ReDoc |
| GET | `/openapi.json` | Especificación OpenAPI |
| GET | `/docs/oauth2-redirect` | Ruta auxiliar de Swagger |

### Interfaz web

| Método | Ruta | Función |
|---|---|---|
| GET | `/web` | Dashboard |
| GET | `/web/jugadores` | Jugadores |
| GET | `/web/entrenamientos` | Entrenamientos |
| GET | `/web/asistencias` | Asistencias |
| GET | `/web/partidos` | Partidos |
| GET | `/web/estadisticas` | Estadísticas |
| GET | `/web/reportes/resumen` | Reportes |

Los cinco módulos CRUD se resuelven mediante `/web/{modulo}`. Los recursos estáticos se sirven en `/static/` y las imágenes locales en `/images/`. Swagger es la referencia para parámetros, esquemas y respuestas exactos.

### Códigos HTTP habituales

| Código | Significado |
|---|---|
| 200 | Operación exitosa |
| 201 | Creación exitosa |
| 204 | Operación sin contenido |
| 401 | Credenciales inválidas o ausentes |
| 404 | Recurso no encontrado |
| 409 | Conflicto de negocio o integridad |
| 413 | Archivo demasiado grande |
| 415 | Formato multimedia no admitido |
| 422 | Validación de entrada |
| 503 | Acceso no configurado |

## 13. Diagramas de secuencia

### Registrar jugador

```mermaid
sequenceDiagram
 actor U as Usuario
 participant W as Interfaz
 participant A as FastAPI
 participant S as Servicio
 participant D as Repositorio SQL
 U->>W: Completar formulario
 W->>A: POST /jugadores
 A->>S: Validar datos y dorsal
 S->>D: Crear registro
 D-->>S: Jugador persistido
 S-->>A: Resultado
 A-->>W: HTTP 201
 W-->>U: Actualizar listado
```

### Consultar fotografía

```mermaid
sequenceDiagram
 actor U as Navegador
 participant A as FastAPI
 participant P as Supabase privado
 U->>A: GET /multimedia/fotos/nombre
 alt Credenciales válidas
 A->>P: Descargar objeto con clave del servidor
 P-->>A: Imagen
 A-->>U: Imagen protegida
 else Sin autorización
 A-->>U: HTTP 401
 end
```

### Generar reporte

```mermaid
sequenceDiagram
 actor U as Usuario
 participant A as FastAPI
 participant S as ServicioReportes
 participant R as Repositorios
 U->>A: GET /reportes/equipo
 A->>S: reporte_equipo()
 S->>R: Consultar registros deportivos
 R-->>S: Datos
 S->>S: Calcular indicadores
 S-->>A: ReporteEquipo
 A-->>U: JSON
```

## 14. Indicadores

| Indicador | Cálculo |
|---|---|
| Jugadores activos e inactivos | Conteo por estado |
| Victorias, empates y derrotas | Comparación de goles a favor y en contra |
| Diferencia de goles | Goles a favor menos goles en contra |
| Porcentaje de victorias | Victorias / partidos × 100 |
| Asistencia individual | Asistencias positivas / registros del jugador × 100 |
| Asistencia promedio del equipo | Media de porcentajes individuales con registros |
| Promedio de minutos | Minutos acumulados / partidos registrados del jugador |

## 15. Estructura del repositorio

```text
gestion_futbol/
├── .github/workflows/   # Integración continua
├── app/                # Configuración, aplicación y seguridad
├── data/               # Persistencia CSV, SQL y multimedia
├── datos/              # Datos locales
├── docs/               # Documentación
├── enums/              # Enumeraciones
├── models/             # Esquemas y tablas
├── pruebas/            # Pruebas automatizadas
├── routers/            # Endpoints REST y web
├── scripts/            # Utilidades
├── servicios/          # Reglas de negocio
├── static/             # CSS y JavaScript
├── templates/          # Plantillas Jinja2
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
├── render.yaml
└── README.md
```

## 16. Instalación local

```bash
git clone https://github.com/tebisua-jpg/gestion_futbol.git
cd gestion_futbol
python -m venv .venv
```

Activar el entorno virtual: Windows PowerShell `.\.venv\Scripts\Activate.ps1`; Linux/macOS `source .venv/bin/activate`.

```bash
pip install -r requirements.txt
```

Crear `.env` a partir de `.env.example` y configurar las variables necesarias. No publicar secretos.

| Variable | Función |
|---|---|
| DATABASE_URL | Conexión PostgreSQL; sin ella se usa CSV |
| STORAGE_BACKEND | local o supabase |
| SUPABASE_URL | URL del proyecto |
| SUPABASE_SERVICE_KEY | Clave privada del servidor |
| SUPABASE_BUCKET | Bucket jugadores |
| APP_USERNAME | Usuario autorizado |
| APP_PASSWORD | Contraseña privada |

```bash
python -m uvicorn main:app --reload
```

Abrir `http://127.0.0.1:8000/web` o `/docs`. Usar `python scripts/cargar_datos_ejemplo.py` únicamente en un entorno de demostración aislado. Las tablas SQL se crean al iniciar; no se migran automáticamente los CSV existentes.

## 17. Seguridad

- Autenticación HTTP Basic en solicitudes de producción y HTTPS mediante Render.
- Endpoint `/salud` accesible para monitoreo.
- Secretos mediante variables de entorno; `.env` excluido de Git.
- Bucket privado y acceso a fotografías mediante endpoint autenticado.
- Validación de tipo, tamaño y contenido de imágenes.
- No publicar credenciales ni datos personales sin autorización.
- La autenticación actual no incluye roles diferenciados ni auditoría completa.
- Rotar credenciales que hayan sido compartidas o expuestas.

## 18. Pruebas y calidad

| Componente | Pruebas aprobadas |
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
| Seguridad | 8 |
| **Total** | **109** |

Última ejecución local registrada: 109 aprobadas, 0 fallidas, 1 advertencia de compatibilidad Starlette/HTTPX, 8.87 segundos. Además, 19 comprobaciones de seguridad exitosas. Las pruebas SQL usan SQLite temporal; la conexión y restricciones de Neon se verificaron mediante consultas de solo lectura. No se ha medido cobertura porcentual.

```bash
python -m pytest -v --tb=short
```

## 19. Integración continua y despliegue

```mermaid
flowchart LR
 D[Desarrollo local] --> G[GitHub main]
 G --> CI[GitHub Actions: pruebas]
 G --> R[Render: despliegue]
 R --> N[(Neon)]
 R --> S[(Supabase)]
 U[Usuario] -->|HTTPS| R
```

GitHub Actions instala dependencias, verifica compatibilidad y ejecuta Pytest. Render aloja la aplicación y utiliza variables de entorno privadas. El despliegue automático depende de la configuración del servicio; no se afirma que CI bloquee el despliegue.

| Configuración Render | Valor |
|---|---|
| Rama | main |
| Build | pip install -r requirements.txt |
| Start | uvicorn main:app --host 0.0.0.0 --port $PORT |
| Health check | /salud |

## 20. Limitaciones y evolución

- Verificar todos los módulos en producción y la impresión en distintos dispositivos.
- Ejecutar pruebas de escritura en PostgreSQL aislado.
- Medir cobertura, rendimiento y disponibilidad.
- Incorporar roles, auditoría, múltiples equipos y notificaciones.
- Revisar la documentación frente a la rúbrica académica.

## 21. Referencias técnicas

- [FastAPI](https://fastapi.tiangolo.com/)
- [SQLModel](https://sqlmodel.tiangolo.com/)
- [PostgreSQL](https://www.postgresql.org/docs/)
- [Neon](https://neon.tech/docs/)
- [Supabase](https://supabase.com/docs)
- [Render](https://render.com/docs)
- [Pytest](https://docs.pytest.org/)
- [Modelo C4](https://c4model.com/)
- [Mermaid](https://mermaid.js.org/)
- [Parky Pets — referencia académica](https://github.com/sigmotoa/Parky-Pets)

## 22. Conclusión

Gestión Fútbol integra arquitectura modular, persistencia relacional, servicios en la nube, validaciones y pruebas automatizadas para centralizar la administración deportiva. La versión 1.0.0 constituye una base funcional para futuras ampliaciones.
