| Decisión | Opción elegida | Alternativa | Razón |
|---|---|---|---|
| Framework | LangGraph | LangChain create_agent | Necesito pausa humana y control de las aristas. |
| Memoria de corto plazo | Checkpointer con thread_id (SQLite) | Reenviar todo el historial a mano | Se guarda solo y permite reanudar tras un reinicio. |
| Memoria de largo plazo | Store por usuario (SQLite) | Un archivo JSON suelto | Se consulta por namespace y es parte del mismo ciclo. |
| Modelo | Gemini gemini-3.5-flash-lite (nivel gratuito) | Un modelo de pago | Costo cero para el curso; los datos son sintéticos. Nota: el manual indica gemini-3.1-flash-lite, pero el 2026-12-07 devolvió repetidamente HTTP 503 (alta demanda); gemini-3.5-flash-lite es el modelo lite gratuito que sí respondió. El cambio es una línea en .env (GEMINI_MODEL). |
| Reintentos de servicios | llamar_api y buscar_en_mcp con tiempo límite y reintentos | Un solo intento | PyPI y el servidor MCP pueden fallar; el agente debe decirlo, no inventar. |