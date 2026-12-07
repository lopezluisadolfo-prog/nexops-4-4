# NexOps — Mesa de servicio multiagente en código

Repositorio: https://github.com/lopezluisadolfo-prog/nexops-4-4

## Problema
La empresa mediana mexicana atiende su mesa de servicio de TI con personas, correo y teléfono. Cada ticket de nivel 1 cuesta alrededor de USD 22 y tarda en promedio 21.96 horas hábiles en resolverse, según los benchmarks publicados citados en el Proyecto 2.4. Las solicitudes repetitivas — restablecer contraseñas, altas y bajas, correo, VPN, impresoras — son las que más tiempo quitan: solo el 10.4% de los contactos se resuelve por autoservicio y cada ticket obliga a buscar a mano la versión vigente del software y la documentación, con respuestas que tardan horas y a veces citan versiones viejas.

## Qué hace el agente
- Lee los tickets abiertos y estima la prioridad de cada uno
- Responde un ticket de soporte con la versión vigente del software (PyPI) y un enlace de la documentación (MCP)
- Envía la confirmación por correo al usuario que la pide **(requiere aprobación humana)**

## Qué NO hace
- No reembolsa ni modifica datos de pago.
- No escribe a direcciones que no sean de usuarios registrados.
- No inventa versiones ni enlaces: si el servicio no responde, lo dice.
- No accede a sistemas de producción de los clientes: la ejecución se simula y se marca como tal.
- No atiende temas fuera de TI (nómina, vacaciones, facturación).

## Instalación (paso a paso)
1. `python -m venv .venv`
2. Activa el entorno: `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\activate` (Windows)
3. `pip install -r requirements.txt`
4. Copia `env_example` a `.env` y pega TU llave de Gemini (el archivo `.env` NO se sube: está en `.gitignore`)
5. **Arranque:** `python src/main.py`

## Servicios externos
| Servicio | Tipo | Para qué |
|---|---|---|
| PyPI (API JSON) | API | Saber la versión más reciente de un paquete antes de responder. |
| Documentación de LangChain (servidor MCP) | MCP | Citar la documentación oficial en la respuesta. |

## Modelo y proveedor
Gemini (`gemini-3.5-flash-lite`), nivel gratuito. Nota: el manual indica `gemini-3.1-flash-lite`, pero el
2026-12-07 devolvió repetidamente HTTP 503 (alta demanda); `gemini-3.5-flash-lite` es el modelo lite
gratuito que sí respondió. El cambio es una línea en `.env` (`GEMINI_MODEL`).

## Estructura
`src/` código (p1 a p5 = una sección de la rúbrica cada uno) · `reporte/` evidencia generada · `.gitignore` · `env_example` · `requirements.txt`

## Seguridad
Ninguna llave está en el código: se leen del `.env`. Los datos son sintéticos.
