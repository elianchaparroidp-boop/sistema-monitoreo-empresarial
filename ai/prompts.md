# Prompts Reutilizables

Usa estas plantillas reemplazando las variables en corchetes `[ ]` según tu necesidad.

## 1. Prompt: Análisis de Código y Debugging
**Uso:** Cuando una ruta o función está arrojando errores.
```text
Actúa como [Rol: Desarrollador Backend]. 
Estoy recibiendo el siguiente error en la consola: 
"[pegar mensaje de error]"
El código involucrado es el siguiente:
```python
[pegar fragmento de código]
```
Por favor, analiza la causa raíz del problema, explica brevemente por qué ocurre y proporciona el código corregido.
```

## 2. Prompt: Generación de Pruebas
**Uso:** Para aumentar la cobertura de pruebas de un nuevo endpoint.
```text
Actúa como [Rol: Ingeniero QA].
He creado un nuevo endpoint en Flask llamado `[nombre_endpoint]` que hace lo siguiente: `[descripción breve]`.
Basado en este código:
```python
[pegar código de la ruta]
```
Redacta 3 casos de prueba manuales (Caminos felices y alternativos) siguiendo el formato del `docs/12_plan_pruebas.md`.
```

## 3. Prompt: Creación de Consultas ORM
**Uso:** Para extraer datos complejos de la BD.
```text
Actúa como [Rol: Desarrollador Backend].
Necesito una consulta SQLAlchemy para la base de datos `sqlite:///corporativo_avanzado.db`.
El requerimiento es: `[explicar qué datos se necesitan, por ejemplo: agrupar las ventas por categoría en el último mes]`.
Los modelos involucrados son:
```python
[pegar definición de las clases Model]
```
Devuelve únicamente el fragmento de código necesario para la consulta.
```
