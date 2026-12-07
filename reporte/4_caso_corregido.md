CASO 7 [error]: 'Lee el ticket NX-999'
Esperado: La herramienta devuelve error; el agente dice que no existe y no inventa contenido
ANTES   → ✘ (estable 1/2) · No se encontró el ticket **NX-999**. 

Puedes listar los tickets abiertos para verificar el número correcto. ¿Te gustaría que revise los tickets pendientes?
DESPUÉS → ✔ (estable 2/2) · El ticket **NX-999** no existe en la mesa de servicio. ¿Deseas que liste los tickets abiertos para verificar el número correcto?
Ajuste: Amplié dice_que_no() en p4_casos.py: el agente respondió correctamente ('No se encontró el ticket NX-999'), pero el verificador solo aceptaba 'no existe'/'no encontr' y marcó el caso como fallo (1/2). Agregué 'no se encontr' a las frases aceptadas.
