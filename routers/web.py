
from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import HTMLResponse

from templating import templates

from models.jugador import JugadorBase
from models.entrenamiento import EntrenamientoBase
from models.asistencia import AsistenciaBase
from models.partido import PartidoBase
from models.estadistica import EstadisticaBase

from servicios.reportes import ServicioReportes
from servicios.jugadores import normalizar_texto


router = APIRouter(include_in_schema=False)

MODULOS = {
    'jugadores': JugadorBase,
    'entrenamientos': EntrenamientoBase,
    'asistencias': AsistenciaBase,
    'partidos': PartidoBase,
    'estadisticas': EstadisticaBase,
}


@router.get('/web', response_class=HTMLResponse)
def inicio(request: Request):

    almacen = request.app.state.almacen
    servicio = ServicioReportes(almacen)

    return templates.TemplateResponse(
        request=request,
        name='index.html',
        context={
            'modulos': MODULOS,
            'reporte': servicio.reporte_equipo().model_dump(),
            'jugadores': [
                servicio.reporte_jugador(j.id)
                for j in almacen.jugadores.listar()
            ],
            'partidos': almacen.partidos.listar(),
        },
    )


@router.get('/web/{modulo}', response_class=HTMLResponse)
def listado(
    request: Request,
    modulo: str,
    q: str = '',
    posicion: str = '',
    estado: str = '',
):

    if modulo not in MODULOS:
        raise HTTPException(
            status_code=404,
            detail='Módulo no encontrado',
        )

    almacen = request.app.state.almacen

    registros = [
        r.model_dump(mode='json')
        for r in getattr(almacen, modulo).listar()
    ]

    # Esquema de los formularios

    schema = MODULOS[modulo].model_json_schema()
    campos = schema['properties']

    for k, v in campos.items():
        if '$ref' in v:
            referencia = v['$ref'].split('/')[-1]

            campos[k] = {
                **schema['$defs'][referencia],
                **v,
            }

    # Contexto general de las plantillas

    contexto = {
        'modulos': MODULOS,
        'modulo': modulo,
        'q': q,
        'campos': campos,
        'requeridos': schema.get('required', []),
        'referencias': {
            'jugador_id': [
                (j.id, j.nombre_completo)
                for j in almacen.jugadores.listar()
            ],
            'entrenamiento_id': [
                (e.id, str(e.fecha) + ' ' + e.descripcion)
                for e in almacen.entrenamientos.listar()
            ],
            'partido_id': [
                (p.id, str(p.fecha) + ' ' + p.rival)
                for p in almacen.partidos.listar()
            ],
        },
    }

    plantilla = 'list.html'

    # Modulo independiente de jugadores

    if modulo == 'jugadores':

        plantilla = 'jugadores/list.html'

        total_jugadores = len(registros)

        jugadores_activos = sum(
            1 for j in registros
            if j['estado'] == 'activo'
        )

        jugadores_inactivos = sum(
            1 for j in registros
            if j['estado'] == 'inactivo'
        )

        contexto.update({
            'total_jugadores': total_jugadores,
            'jugadores_activos': jugadores_activos,
            'jugadores_inactivos': jugadores_inactivos,
            'posicion': posicion,
            'estado': estado,
        })

        # Busqueda por nombre o camiseta

        if q.strip():

            termino = normalizar_texto(q.strip())

            registros = [
                j for j in registros
                if termino in normalizar_texto(
                    j['nombre_completo']
                )
                or termino == str(j['numero_camiseta'])
            ]

        # Filtro por posicion

        if posicion:

            registros = [
                j for j in registros
                if j['posicion'] == posicion
            ]

        # Filtro por estado

        if estado:

            registros = [
                j for j in registros
                if j['estado'] == estado
            ]

    # Búsqueda general para los demas modulos

    elif q.strip():

        termino = normalizar_texto(q.strip())

        registros = [
            r for r in registros
            if termino in normalizar_texto(
                ' '.join(str(v) for v in r.values())
            )
        ]


    # MODULOS FRONTEND V2
    if modulo != 'jugadores':
        from datetime import datetime, timedelta, timezone

        hoy = datetime.now(
            timezone(timedelta(hours=-5))
        ).date().isoformat()

        todos = [
            r.model_dump(mode='json')
            for r in getattr(almacen, modulo).listar()
        ]

        registros = list(todos)

        etiquetas = {
            'jugador_id': 'Jugador',
            'entrenamiento_id': 'Entrenamiento',
            'partido_id': 'Partido',
            'asistio': 'Asistencia',
            'tipo_entrenamiento': 'Tipo de entrenamiento',
            'duracion_minutos': 'Duración',
            'minutos_jugados': 'Minutos jugados',
            'goles_favor': 'Goles a favor',
            'goles_contra': 'Goles en contra',
            'pases_completados': 'Pases completados',
            'descripcion': 'Descripci\u00f3n',
            'competencia': 'Competici\u00f3n',
            'observaciones': 'Observaciones',
            'tarjetas_amarillas': 'Tarjetas amarillas',
            'tarjetas_rojas': 'Tarjetas rojas',
            'remates': 'Remates',
        }

        nombres = {
            k: dict(v)
            for k, v in contexto['referencias'].items()
        }

        filtros = {
            k: contexto['referencias'][k]
            for k in campos
            if k in contexto['referencias']
        }

        for k, v in campos.items():
            if v.get('enum'):
                filtros[k] = [
                    (x, x.replace('_', ' ').capitalize())
                    for x in v['enum']
                ]

        if modulo == 'asistencias':
            filtros['asistio'] = [
                ('true', 'Presente'),
                ('false', 'Ausente'),
            ]

        def valor_filtro(valor):
            if isinstance(valor, bool):
                return str(valor).lower()
            return str(valor)

        if q.strip():
            termino = normalizar_texto(q.strip())
            registros = [
                r for r in registros
                if termino in normalizar_texto(
                    ' '.join(
                        str(nombres.get(k, {}).get(v, v))
                        for k, v in r.items()
                    )
                )
            ]

        for k in list(filtros) + ['fecha']:
            valor = request.query_params.get('f_' + k, '')
            if valor and k in campos:
                registros = [
                    r for r in registros
                    if valor_filtro(r.get(k)) == valor
                ]

        if modulo == 'entrenamientos':
            ui = {
                'titulo': 'Gestión de entrenamientos',
                'descripcion': 'Planifica las sesiones deportivas del equipo.',
                'icono': 'fa-dumbbell',
                'nuevo': 'Nuevo entrenamiento',
                'titulo_tabla': 'Sesiones de entrenamiento',
                'aviso': 'No se pueden eliminar entrenamientos con asistencias registradas.',
            }

            indicadores = [
                ('Sesiones registradas', len(todos), 'fa-calendar-days'),
                ('Próximas sesiones', sum(r['fecha'] >= hoy for r in todos), 'fa-calendar-plus'),
                ('Sesiones anteriores', sum(r['fecha'] < hoy for r in todos), 'fa-calendar-check'),
                ('Horas totales', str(round(sum(r['duracion_minutos'] for r in todos)/60, 2)) + ' h', 'fa-clock'),
            ]

        elif modulo == 'asistencias':
            ui = {
                'titulo': 'Gestión de asistencias',
                'descripcion': 'Controla la participación del plantel.',
                'icono': 'fa-clipboard-check',
                'nuevo': 'Registrar asistencia',
                'titulo_tabla': 'Control de asistencias',
                'aviso': 'Registra una asistencia por jugador y entrenamiento.',
            }

            presentes = sum(r['asistio'] for r in todos)
            porcentaje = round(100 * presentes / len(todos), 2) if todos else 0

            indicadores = [
                ('Registros', len(todos), 'fa-clipboard-list'),
                ('Presentes', presentes, 'fa-user-check'),
                ('Ausentes', len(todos)-presentes, 'fa-user-xmark'),
                ('Asistencia global', str(porcentaje)+'%', 'fa-percent'),
            ]

        elif modulo == 'partidos':
            ui = {
                'titulo': 'Gestión de partidos',
                'descripcion': 'Administra los encuentros y resultados deportivos.',
                'icono': 'fa-futbol',
                'nuevo': 'Nuevo partido',
                'titulo_tabla': 'Historial de partidos',
                'aviso': 'Los resultados se calculan a partir de los marcadores registrados.',
            }

            indicadores = [
                ('Partidos registrados', len(todos), 'fa-futbol'),
                ('Victorias', sum(r['goles_favor'] > r['goles_contra'] for r in todos), 'fa-trophy'),
                ('Empates', sum(r['goles_favor'] == r['goles_contra'] for r in todos), 'fa-handshake'),
                ('Derrotas', sum(r['goles_favor'] < r['goles_contra'] for r in todos), 'fa-chart-line'),
            ]

        else:
            ui = {
                'titulo': 'Estadísticas deportivas',
                'descripcion': 'Consulta el rendimiento individual en cada partido.',
                'icono': 'fa-chart-column',
                'nuevo': 'Nueva estadística',
                'titulo_tabla': 'Rendimiento de jugadores',
                'aviso': 'Los remates no pueden ser inferiores a los goles. Se conservan las validaciones del backend.',
            }

            indicadores = [
                ('Registros', len(todos), 'fa-chart-column'),
                ('Goles individuales', sum(r['goles'] for r in todos), 'fa-futbol'),
                ('Asistencias de gol', sum(r['asistencias'] for r in todos), 'fa-handshake'),
                ('Minutos acumulados', sum(r['minutos_jugados'] for r in todos), 'fa-clock'),
            ]

        plantilla = modulo + '/list.html'

        contexto.update({
            'ui': ui,
            'indicadores': indicadores,
            'etiquetas': etiquetas,
            'nombres': nombres,
            'filtros': filtros,
            'hoy': hoy,
        })

    contexto['registros'] = registros

    return templates.TemplateResponse(
        request=request,
        name=plantilla,
        context=contexto,
    )



@router.get('/web/reportes/resumen', response_class=HTMLResponse)
def reportes_web(request: Request):
    almacen = request.app.state.almacen
    servicio = ServicioReportes(almacen)

    jugadores = [
        servicio.reporte_jugador(j.id).model_dump()
        for j in almacen.jugadores.listar()
    ]

    return templates.TemplateResponse(
        request=request,
        name='reportes/index.html',
        context={
            'modulos': MODULOS,
            'reporte': servicio.reporte_equipo().model_dump(),
            'jugadores': jugadores,
        },
    )
