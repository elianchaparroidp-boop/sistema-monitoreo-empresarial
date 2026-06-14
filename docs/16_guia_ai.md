# Guía de Uso de IA (Rules y Agents)

Este proyecto incorpora el uso de Inteligencia Artificial (IA) estructurada como apoyo para el desarrollo, documentación y mantenimiento.

## Estructura de la Carpeta `ai/`

La estrategia se basa en tres pilares que se encuentran documentados en la carpeta `ai/`:

1. **`rules.md` (Reglas):** Define el contexto estándar del proyecto. Asegura que cualquier asistente o IA que lea el código entienda las convenciones (por ejemplo: framework usado, estilos de codificación, estructura de carpetas).
2. **`agents.md` (Agentes):** Establece roles o "personas" para la IA. Dependiendo de la tarea a realizar, se le pedirá a la IA que asuma el rol de Arquitecto, Desarrollador Frontend, Backend o QA, limitando su contexto y mejorando sus respuestas.
3. **`prompts.md` (Instrucciones Reutilizables):** Colección de plantillas de prompts probadas que facilitan realizar tareas rutinarias de manera eficiente (como generar casos de uso a partir de código, refactorizar funciones o escribir pruebas unitarias).

## ¿Cómo utilizarlo en el desarrollo diario?

1. Al abrir tu IDE o chat con la IA, carga primero el archivo `ai/rules.md` como contexto base.
2. Si tienes un problema específico (ej. CSS roto), copia la definición del Frontend de `ai/agents.md` y úsala como instrucción de sistema (System Prompt).
3. Selecciona un prompt de la lista en `ai/prompts.md`, reemplaza las variables por tu problema actual y ejecútalo.
