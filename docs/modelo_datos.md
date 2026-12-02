# Modelo de datos

Diagrama entidad-relación de las cinco entidades del sistema (GitHub lo dibuja automáticamente).

```mermaid
erDiagram
    JUGADOR ||--o{ ASISTENCIA : "registra"
    ENTRENAMIENTO ||--o{ ASISTENCIA : "tiene"
    JUGADOR ||--o{ ESTADISTICA_PARTIDO : "genera"
    PARTIDO ||--o{ ESTADISTICA_PARTIDO : "tiene"

    JUGADOR {
        int id PK
        string nombre_completo
        int edad
        enum posicion "portero, defensa, mediocampista, delantero"
        int numero_camiseta "unico"
        float estatura "metros"
        float peso "kg"
        string foto "opcional"
        enum estado "activo, lesionado, suspendido, inactivo"
    }

    ENTRENAMIENTO {
        int id PK
        date fecha
        enum tipo_entrenamiento "fisico, tecnico, tactico, recuperacion, porteros, balon_parado"
        int duracion_minutos
        string descripcion
    }

    ASISTENCIA {
        int id PK
        int jugador_id FK
        int entrenamiento_id FK
        bool asistio
    }

    PARTIDO {
        int id PK
        string rival
        string competencia
        date fecha
        int goles_favor
        int goles_contra
    }

    ESTADISTICA_PARTIDO {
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

## Relaciones

| Relación | Cardinalidad | Regla |
|---|---|---|
| Jugador – Asistencia | 1 a N | Un jugador tiene muchas asistencias |
| Entrenamiento – Asistencia | 1 a N | Un entrenamiento tiene muchas asistencias |
| Jugador – Estadística | 1 a N | Un jugador tiene una estadística por partido |
| Partido – Estadística | 1 a N | Un partido tiene estadísticas de varios jugadores |

`ASISTENCIA` y `ESTADISTICA_PARTIDO` son tablas intermedias: resuelven las relaciones muchos a muchos entre Jugador–Entrenamiento y Jugador–Partido.

## Restricciones de integridad

- `numero_camiseta` es único entre jugadores.
- (`jugador_id`, `entrenamiento_id`) es único en `ASISTENCIA`.
- (`jugador_id`, `partido_id`) es único en `ESTADISTICA_PARTIDO`.
- La suma de `goles` de las estadísticas de un partido no puede superar `goles_favor`.
- `DELETE` de jugador es lógico (estado `inactivo`); la eliminación definitiva (`?permanente=true`) se bloquea si tiene registros.
- No se puede eliminar un entrenamiento o partido con registros dependientes.

## Clases Pydantic (`app/esquemas/`)

| Archivo | Entrada (crear/actualizar) | Almacenado (con `id`) |
|---|---|---|
| `jugador.py` | `JugadorBase` | `Jugador` |
| `entrenamiento.py` | `EntrenamientoBase` | `Entrenamiento` |
| `asistencia.py` | `AsistenciaBase` | `Asistencia` |
| `partido.py` | `PartidoBase` | `Partido` |
| `estadistica.py` | `EstadisticaBase` | `EstadisticaPartido` |
| `reportes.py` | — | `ReporteJugador`, `ReporteEquipo` |
