"""Arranque del agente por terminal:  python src/main.py"""
import os, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from dotenv import load_dotenv
load_dotenv(AQUI.parent / ".env")                     # las llaves vienen del .env (que NO se sube a GitHub)
if not os.environ.get("GEMINI_API_KEY"):
    sys.exit("Falta GEMINI_API_KEY: copia env_example a .env y pega TU llave de Gemini.")

import motor
import p2_diseno as p2, p3_herramientas as p3, p5_controles as p5

checkpointer, store = motor.crear_memoria(p2.PERSISTENTE, ruta=str(AQUI.parent / "memoria_agente.db"))
agente = motor.construir_agente(p3.HERRAMIENTAS, p3.TIER, p2.PROMPT, max_mensajes=p2.MAX_MENSAJES,
                                decidir=p5.decidir, redactar=p5.redactar, filtro_entrada=p5.filtro_entrada,
                                checkpointer=checkpointer, store=store)
usuario = input("Tu nombre de usuario (para la memoria de largo plazo) [demo]: ").strip() or "demo"
motor.conversacion_interactiva(agente, usuario=usuario, hilo=f"{usuario}-sesion")
