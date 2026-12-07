# ✏️ SECCIÓN 1 · PROBLEMA Y ALCANCE (15 pts)  ·  archivo: p1_alcance.py
# NexOps — mesa de servicio multiagente en código (Proyecto 4.4).
# Continuación del Proyecto 3.4 (mismo sistema, ahora en código con LangGraph).
# Cifras del Proyecto 2.4 (benchmarks publicados citados por tabla en el 2.4):
#   costo por ticket nivel 1 USD 22 · MTTR 21.96 h · autoservicio 10.4% · CSAT 74.4%.

PROYECTO = {
    # ── Nombre corto del proyecto (aparece en el README y en LangSmith)
    "nombre": "NexOps — Mesa de servicio multiagente en código",

    # ── Los cuatro elementos que pide la rúbrica: situación, brecha, impacto y necesidad
    "situacion": ("La empresa mediana mexicana atiende su mesa de servicio de TI con personas, correo y "
                  "teléfono. Cada ticket de nivel 1 cuesta alrededor de USD 22 y tarda en promedio 21.96 horas "
                  "hábiles en resolverse, según los benchmarks publicados citados en el Proyecto 2.4."),
    "brecha":    ("Las solicitudes repetitivas — restablecer contraseñas, altas y bajas, correo, VPN, "
                  "impresoras — son las que más tiempo quitan: solo el 10.4% de los contactos se resuelve por "
                  "autoservicio y cada ticket obliga a buscar a mano la versión vigente del software y la "
                  "documentación, con respuestas que tardan horas y a veces citan versiones viejas."),
    "impacto":   ("Los empleados esperan casi un día hábil por una respuesta, quedan bloqueados y no dejan "
                  "trabajar a los ingenieros; la empresa paga USD 22 por un ticket que un agente podría "
                  "preparar en minutos, y la satisfacción (CSAT 74.4%) queda por debajo del 80% aceptable."),
    "necesidad": ("Un agente en código que lea los tickets abiertos, estime su prioridad, responda lo rutinario "
                  "con la versión vigente del software y un enlace de la documentación verificables, y que pida "
                  "aprobación humana antes de ejecutar cualquier acción irreversible, como enviar un correo "
                  "de confirmación."),

    # ── 2 o 3 tareas: (tarea verificable, ¿requiere aprobación humana?, razón de la aprobación)
    "tareas": [
        ("Lee los tickets abiertos y estima la prioridad de cada uno", False, ""),
        ("Responde un ticket de soporte con la versión vigente del software (PyPI) y un enlace de la documentación (MCP)", False, ""),
        ("Envía la confirmación por correo al usuario que la pide", True,
         "Un correo sale de la organización y no se puede deshacer; si el destinatario es incorrecto se filtran datos."),
    ],

    # ── Lo que el agente NO hace (tan importante como lo que hace)
    "no_hace": [
        "No reembolsa ni modifica datos de pago.",
        "No escribe a direcciones que no sean de usuarios registrados.",
        "No inventa versiones ni enlaces: si el servicio no responde, lo dice.",
        "No accede a sistemas de producción de los clientes: la ejecución se simula y se marca como tal.",
        "No atiende temas fuera de TI (nómina, vacaciones, facturación).",
    ],

    # ── Requisitos funcionales (qué debe poder hacer) y no funcionales (latencia, costo, persistencia, seguridad)
    "requisitos_funcionales": [
        "Listar y leer tickets abiertos.",
        "Consultar la versión más reciente de un paquete en PyPI.",
        "Buscar en la documentación mediante un servidor MCP en línea.",
        "Enviar un correo de confirmación solo con aprobación humana.",
    ],
    "requisitos_no_funcionales": [
        "Responder cada solicitud en menos de 30 s con el modelo gratuito.",
        "Recordar las preferencias del usuario aunque el programa se reinicie.",
        "Seguridad: ninguna llave en el código y ningún teléfono ni correo personal sin redactar en las respuestas.",
    ],
}

# ── El enlace de TU repositorio de GitHub (acceso de lectura para tu docente). Va también en la portada del reporte.
# Usuario de Luis: lopezluisadolfo-prog (verificado 2026-12-07). El repositorio aún no existe en GitHub:
# hay que crearlo y subir el código (requiere autenticación de Luis); el remote ya está configurado en local.
ENLACE_REPO = "https://github.com/lopezluisadolfo-prog/nexops-4-4"
