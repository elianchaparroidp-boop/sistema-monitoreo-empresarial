# Arquitectura General

El "Sistema de Monitoreo Empresarial" sigue una arquitectura monolítica tradicional cliente-servidor, basada en el patrón Modelo-Vista-Controlador (MVC), adaptado al framework Flask de Python.

## Componentes Principales

1. **Cliente (Frontend):**
   - **Vista:** Plantillas HTML procesadas por Jinja2 (`login.html`, `panel.html`).
   - **Presentación:** Archivos CSS y JavaScript alojados en la carpeta `static/` para la lógica del lado del cliente, responsividad y renderizado de gráficos dinámicos (usando endpoints JSON).

2. **Servidor de Aplicaciones (Backend):**
   - **Controlador (`app.py`):** Servidor web Flask que gestiona el enrutamiento HTTP, maneja el estado de la aplicación, controla el acceso a la base de datos y provee endpoints tanto de consumo web como de APIs (JSON).
   - **Motor de Exportación:** Un módulo especializado dentro del controlador que utiliza la librería `pandas` para análisis de datos y `openpyxl` para la construcción robusta del archivo Excel con tablas dinámicas y gráficos nativos.

3. **Capa de Datos (Modelo):**
   - **Modelos de Dominio (`modelos.py` / `app.py`):** Clases ORM (Object-Relational Mapping) usando `SQLAlchemy` (`ReporteTienda` y `VentaSucursal`).
   - **Almacenamiento Físico:** Base de datos SQLite (`corporativo_avanzado.db`) guardada en el entorno local (usualmente en la carpeta `instance/`).

## Diagrama de Flujo de Datos

```mermaid
graph TD
    A[Navegador del Usuario] -->|Peticiones HTTP/REST| B(Flask App Controller)
    B -->|Consultas ORM| C[SQLAlchemy]
    C -->|Lectura/Escritura| D[(SQLite DB)]
    B -->|Renderizado| E[Jinja2 Templates]
    B -->|Análisis| F[Pandas DataFrame]
    F -->|Exportación| G[OpenPyXL Engine]
    G -->|Archivo .xlsx| A
    E -->|HTML/CSS/JS| A
```
