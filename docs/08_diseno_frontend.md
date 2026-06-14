# Diseño del Frontend

## Estructura de Interfaz

El frontend está diseñado como una aplicación web tradicional multipágina con dos vistas principales:
1. **Pantalla de Inicio de Sesión (`login.html`):**
   - Interfaz limpia y centrada para ingresar credenciales.
   - Enfoque minimalista para evitar distracciones.

2. **Panel de Control (`panel.html`):**
   - **Navegación / Encabezado:** Título de la aplicación y botón de cierre de sesión (opcional).
   - **Tarjetas de Métricas (KPIs):** Bloques visuales en la parte superior mostrando Total de Reportes, Efectividad (%), Reportes Normales y Alertas.
   - **Formularios de Ingreso:** 
     - Sección para registrar nuevos reportes operativos.
     - Sección para registrar nuevas ventas.
   - **Gráficos:** Contenedor central (usualmente usando Chart.js u otra librería en JS) alimentado por el endpoint `/api/datos-grafica`.
   - **Tablas de Datos:** 
     - Tabla interactiva para el Historial de Operaciones.
     - Tabla interactiva para el Historial de Ventas.
   - **Botones de Acción:** Botón para desencadenar la exportación a Excel, con un selector de filtros (Todos, Normal, Alertas).

## Tecnologías Utilizadas
- **Estructura:** HTML5.
- **Estilos:** CSS3 nativo o a través de un framework CSS integrado.
- **Dinamismo:** Vanilla JavaScript para peticiones asíncronas (`fetch` a `/api/datos-grafica`) y renderizado del gráfico de estado operativo.
- **Plantillas:** Motor Jinja2 de Flask para renderizar el estado inicial de las tablas y el valor de los KPIs directamente desde el servidor antes de enviarlos al cliente.
