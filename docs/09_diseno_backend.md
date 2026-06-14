# Diseño del Backend

## Estructura del Servidor

El backend está construido con Python y Flask, estructurado de la siguiente manera:

1. **Módulo Principal (`app.py`):**
   - Contiene la configuración de la base de datos `sqlite:///corporativo_avanzado.db`.
   - Inicializa la instancia de SQLAlchemy.
   - Contiene todos los decoradores de rutas HTTP.

2. **Controladores de Enrutamiento:**
   - `@app.route('/')`: Renderiza la vista de inicio.
   - `@app.route('/autenticar', methods=['POST'])`: Maneja la lógica de validación (hardcoded temporalmente a "admin"/"1234").
   - `@app.route('/panel')`: Extrae datos mediante ORM, calcula las métricas básicas y renderiza la vista principal.
   - `@app.route('/enviar-reporte', methods=['POST'])`: Recibe datos de un formulario y crea un objeto `ReporteTienda` en la BD.
   - `@app.route('/registrar-venta', methods=['POST'])`: Recibe datos y crea un objeto `VentaSucursal` en la BD.
   - `@app.route('/api/datos-grafica')`: Endpoint JSON para proveer frecuencias de estatus de reportes.

3. **Motor de Reportes Dinámicos (`/exportar-excel`):**
   - **Extracción:** Filtra la base de datos usando SQLAlchemy dependiendo del parámetro `estatus` (GET).
   - **Transformación:** Convierte los objetos a `pandas.DataFrame`.
   - **Generación de Tabla Dinámica:** Utiliza `pd.pivot_table` sobre las ventas para cruzar Sucursales vs Categorías.
   - **Construcción del Archivo:** Usa `openpyxl` sobre `io.BytesIO` para no almacenar archivos en disco.
   - **Estilización Nativa:** Aplica fuentes, bordes y colores específicos usando clases de `openpyxl.styles`.
   - **Gráfica Nativa:** Crea una gráfica de pastel tipo KPI inyectando un objeto `PieChart` directamente en el XML del Excel generado.
