# Reglas del Proyecto (System Context)

Estas reglas definen el contexto global del proyecto "Sistema de Monitoreo Empresarial" para la Inteligencia Artificial.

## Contexto Técnico
- **Framework Web:** Python con Flask.
- **Base de Datos:** SQLite (mediante SQLAlchemy).
- **Procesamiento de Datos:** Pandas.
- **Exportación:** OpenPyXL (manipulación estricta sin corromper metadatos nativos del XML).
- **Frontend:** Jinja2 Templates, HTML5, CSS y JS puro.

## Reglas de Codificación Backend
1. **Rutas Flask:** Siempre usar la convención de nombres con guiones para los endpoints (`/enviar-reporte` en lugar de `/enviar_reporte`).
2. **Consultas BD:** Evitar cargar todos los registros en memoria para filtrar; usar filtros a nivel de ORM (`query.filter()`).
3. **Exportador Excel:** Cualquier cambio a la función `/exportar-excel` requiere máxima precaución para no deshabilitar la generación del gráfico nativo (PieChart). No manipular la paleta de colores de celdas internas si no es indispensable.

## Reglas de Codificación Frontend
1. **Sin frameworks JS pesados:** No usar React/Vue/Angular en esta fase. Mantener el uso de Vanilla JS y Fetch API.
2. **Responsividad:** Las tablas de datos y gráficos deben ser navegables o contener `overflow-x: auto` para visualización móvil.

## Reglas de Documentación
1. **Formato:** Todo se documenta en Markdown (`.md`).
2. **Idioma:** Español.
3. **Ubicación:** Todo cambio arquitectónico debe reflejarse en la carpeta `docs/`.
