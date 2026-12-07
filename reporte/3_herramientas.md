| Herramienta | Tipo | Nivel | Argumentos | Para qué sirve |
|---|---|---|---|---|
| listar_tickets_abiertos | librería | 1 | — | Lista los tickets abiertos de la mesa de servicio NexOps (id, asunto y |
| leer_ticket | librería | 1 | ticket_id | Lee el contenido completo de UN ticket de NexOps por su id (por ejempl |
| consultar_cliente | librería | 1 | cliente_id | Consulta la ficha de un usuario por su id (por ejemplo U-01): nombre,  |
| responder_ticket | librería | 2 | ticket_id, mensaje | Agrega una respuesta al ticket para el usuario. No lo cierra. |
| cerrar_ticket | librería | 2 | ticket_id | Cierra un ticket que ya fue atendido. |
| enviar_correo | librería | 3 | destinatario, asunto, cuerpo | Envía un correo electrónico (en este laboratorio es simulado: solo se  |
| estimar_prioridad | propia | 1 | ticket_id | Estima la prioridad (alta, media o baja) de un ticket de NexOps según  |
| version_en_pypi | API | 1 | paquete | Consulta en PyPI la versión más reciente publicada de un paquete de Py |
| buscar_documentacion | MCP | 1 | consulta | Busca en la documentación oficial de LangChain y LangGraph (servidor M |