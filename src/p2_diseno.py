# ✏️ SECCIÓN 2 · DISEÑO DEL AGENTE (20 pts)  ·  archivo: p2_diseno.py
# El diagrama de tu reporte debe coincidir 1 a 1 con este código: si cambias algo aquí, cambia el diagrama.

# ── Instrucción de sistema. Dice QUÉ hace el agente; NO es un control de seguridad (eso va en p5_controles.py).
PROMPT = """Eres el agente de NexOps, la mesa de servicio de TI en español para empresas medianas en México.
Usa las herramientas para leer tickets, estimar su prioridad, responderlos y, cuando el usuario lo pida, enviar confirmación por correo.
Para saber la versión vigente de un paquete usa version_en_pypi; para citar documentación usa buscar_documentacion. Nunca inventes versiones ni enlaces.
Si falta un dato (por ejemplo el número de ticket), pídelo en vez de inventarlo. Responde en español y de forma breve."""

# ── Memoria. True = SQLite en un archivo (sobrevive a un reinicio); False = en RAM (se pierde).
PERSISTENTE = True
MAX_MENSAJES = 24          # cuántos mensajes recientes ve el modelo en cada vuelta (corto plazo)

# ── Qué guarda tu memoria y dónde. Escríbelo con TUS palabras: lo pide la rúbrica.
MEMORIA = {
    "corto_plazo": "La conversación (lista de mensajes) del hilo, guardada por el checkpointer con el thread_id.",
    "largo_plazo": "Datos y preferencias estables del usuario (idioma, formato de respuesta), guardados en el store por usuario.",
    "al_reiniciar": "Con PERSISTENTE=True, el checkpointer y el store viven en un archivo SQLite (memoria_agente.db) y se vuelven a leer al arrancar: la conversación del hilo y las preferencias sobreviven al reinicio.",
}

# ── Decisión de diseño: ¿LangChain o LangGraph? Justifícala con un requisito NO funcional.
DECISION = {
    "framework": "LangGraph",
    "requisito_no_funcional": "Pausar para aprobación humana antes de enviar un correo y recuperar el estado tras un reinicio (estado persistente).",
    "alternativa": "LangChain create_agent, que oculta el bucle y no deja poner la política entre «el modelo pide» y «se ejecuta».",
    "razon": "El nodo de herramientas guardado (política + interrupt + bitácora) solo es posible controlando las aristas del grafo.",
    "enrutamiento": "Después de «agente», si el último mensaje trae tool_calls va a «herramientas»; si no, termina.",
    "paro": "El modelo responde con texto, o se alcanza recursion_limit (límite de pasos), o el humano rechaza la acción.",
}

# ── Tabla de decisiones de diseño: (decisión, opción elegida, alternativa, razón). Agrega las tuyas.
DECISIONES_DISENO = [
    ("Framework", "LangGraph", "LangChain create_agent", "Necesito pausa humana y control de las aristas."),
    ("Memoria de corto plazo", "Checkpointer con thread_id (SQLite)", "Reenviar todo el historial a mano", "Se guarda solo y permite reanudar tras un reinicio."),
    ("Memoria de largo plazo", "Store por usuario (SQLite)", "Un archivo JSON suelto", "Se consulta por namespace y es parte del mismo ciclo."),
    ("Modelo", "Gemini gemini-3.5-flash-lite (nivel gratuito)", "Un modelo de pago", "Costo cero para el curso; los datos son sintéticos. Nota: el manual indica gemini-3.1-flash-lite, pero el 2026-12-07 devolvió repetidamente HTTP 503 (alta demanda); gemini-3.5-flash-lite es el modelo lite gratuito que sí respondió. El cambio es una línea en .env (GEMINI_MODEL)."),
    ("Reintentos de servicios", "llamar_api y buscar_en_mcp con tiempo límite y reintentos", "Un solo intento", "PyPI y el servidor MCP pueden fallar; el agente debe decirlo, no inventar."),
]
