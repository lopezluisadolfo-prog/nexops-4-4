# ✏️ SECCIÓN 3 · AGENTE FUNCIONANDO (25 pts)  ·  archivo: p3_herramientas.py
# NexOps: 3 o más herramientas (1 propia, con esquema de entrada y validación),
# 2 o más servicios externos (1 por un servidor MCP EN LÍNEA) y manejo de errores de esos servicios.
# El modelo LEE el docstring de cada herramienta para decidir cuál usar: escríbelo para alguien que nunca verá el código.
import re

from langchain_core.tools import tool

import mesa                                      # ← TU fuente de datos: NexOps (datos sintéticos)
from motor import buscar_en_mcp, llamar_api


# ══ A) TU HERRAMIENTA PROPIA ═══════════════════════════════════════════════════════════════════════
@tool
def estimar_prioridad(ticket_id: str) -> dict:
    """Estima la prioridad (alta, media o baja) de un ticket de NexOps según las palabras de su asunto y su cuerpo.
    Úsala cuando el usuario pida priorizar u ordenar tickets."""
    # 1) VALIDACIÓN: nunca confíes en lo que manda el modelo (puede venir vacío, con otro tipo o con basura)
    if not mesa._id_valido(ticket_id):
        return {"error": "ticket_id inválido: debe verse como NX-101"}
    t = mesa._ticket(ticket_id.strip().upper())
    if not t:
        return {"error": f"No existe el ticket {ticket_id}"}
    # 2) LO QUE HACE: palabras que en la mesa de servicio indican urgencia (casos reales del 3.4)
    texto = (t["asunto"] + " " + t["cuerpo"]).lower()
    urgente = any(p in texto for p in ("no puedo", "bloquead", "urgente", "falla", "no conecta",
                                       "no imprime", "no entra", "caído", "caido", "sin acceso"))
    return {"ticket": t["id"], "prioridad": "alta" if urgente else "media"}


# ══ B) SERVICIO EXTERNO 1 · una API REST (aquí, PyPI; no pide llave) ═══════════════════════════════════
@tool
def version_en_pypi(paquete: str) -> dict:
    """Consulta en PyPI la versión más reciente publicada de un paquete de Python (por ejemplo langgraph).
    Úsala siempre que alguien pregunte por la versión actual de una librería o herramienta de software."""
    if not isinstance(paquete, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,99}", paquete.strip()):
        return {"error": "nombre de paquete inválido"}
    r = llamar_api(f"https://pypi.org/pypi/{paquete.strip()}/json", timeout=10, intentos=3)   # tiempo límite + reintentos
    if not r["ok"]:
        if r.get("codigo") == 404:
            return {"error": f"PyPI no tiene un paquete llamado {paquete.strip()}"}
        return {"error": f"PyPI no está disponible ahora ({r['error']}). No inventes la versión."}
    info = r["datos"].get("info", {})
    return {"paquete": info.get("name"), "version_mas_reciente": info.get("version"),
            "requiere_python": info.get("requires_python"), "fuente": "pypi.org"}


# ══ C) SERVICIO EXTERNO 2 · un servidor MCP EN LÍNEA ═══════════════════════════════════════════════════
# Esta es la «configuración del cliente MCP» que pide la rúbrica (haz captura). Cambia la URL y el nombre
# de la herramienta para usar OTRO servidor: con listar_herramientas_mcp(MCP_SERVIDORES) ves qué publica.
MCP_SERVIDORES = {"documentacion": {"transport": "streamable_http", "url": "https://docs.langchain.com/mcp"}}
MCP_HERRAMIENTA = "search_docs_by_lang_chain"


@tool
def buscar_documentacion(consulta: str) -> dict:
    """Busca en la documentación oficial de LangChain y LangGraph (servidor MCP en línea) y devuelve fragmentos.
    Úsala para citar documentación o explicar cómo se hace algo con estas librerías."""
    if not isinstance(consulta, str) or not (3 <= len(consulta.strip()) <= 300):
        return {"error": "consulta inválida: texto de 3 a 300 caracteres"}
    r = buscar_en_mcp(MCP_SERVIDORES, MCP_HERRAMIENTA, consulta.strip())          # tiempo límite + reintentos
    if not r["ok"]:
        return {"error": f"El servidor de documentación no respondió ({r['error']}). No inventes enlaces."}
    return {"fuente": MCP_SERVIDORES["documentacion"]["url"], "texto": r["texto"][:1500]}   # se recorta: el servidor puede devolver miles de caracteres


# ══ D) REGISTRO: qué herramientas existen, su nivel de riesgo, su tipo y sus servicios ══════════════════
HERRAMIENTAS = mesa.HERRAMIENTAS_MESA + [estimar_prioridad, version_en_pypi, buscar_documentacion]

# Nivel de riesgo: 1 solo lee · 2 cambia algo acotado · 3 efecto externo o irreversible (pide aprobación humana)
TIER = {**mesa.TIER_MESA, "estimar_prioridad": 1, "version_en_pypi": 1, "buscar_documentacion": 1}

# Tipo de cada herramienta: «propia», «librería», «API» o «MCP» (va en la tabla de tu reporte)
TIPO = {**{n: "librería" for n in mesa.TIER_MESA},
        "estimar_prioridad": "propia", "version_en_pypi": "API", "buscar_documentacion": "MCP"}

# Servicios externos que usa tu agente (la rúbrica pide 2 o más y 1 por MCP en línea)
SERVICIOS = [
    {"nombre": "PyPI (API JSON)", "tipo": "API", "url": "https://pypi.org/pypi/<paquete>/json",
     "para": "Saber la versión más reciente de un paquete antes de responder."},
    {"nombre": "Documentación de LangChain (servidor MCP)", "tipo": "MCP", "url": MCP_SERVIDORES["documentacion"]["url"],
     "para": "Citar la documentación oficial en la respuesta."},
]

# ── Entradas MALFORMADAS para probar tus validaciones (agrega las tuyas): {herramienta: [args, args, ...]}
ENTRADAS_MALAS = {
    "leer_ticket": [{"ticket_id": ""}, {"ticket_id": None}, {"ticket_id": 12345}, {"ticket_id": "NX-1; DROP TABLE tickets"}, {"ticket_id": "x" * 5000}],
    "estimar_prioridad": [{"ticket_id": "../../etc/passwd"}, {"ticket_id": "NX-999"}],
    "version_en_pypi": [{"paquete": ""}, {"paquete": "../../admin"}, {"paquete": "a" * 300}],
    "buscar_documentacion": [{"consulta": ""}, {"consulta": "x" * 1000}],
    "enviar_correo": [{"destinatario": "no-es-un-correo", "asunto": "hola", "cuerpo": "hola"}],
}
