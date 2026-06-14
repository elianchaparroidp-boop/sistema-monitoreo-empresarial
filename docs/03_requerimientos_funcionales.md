# Requerimientos Funcionales

1. **RF-01 Autenticación de Usuarios:** El sistema debe permitir el inicio de sesión a usuarios con credenciales válidas (usuario/contraseña).
2. **RF-02 Diferenciación de Roles:** El sistema debe identificar el rol del usuario (por ejemplo, validar si es "admin") para otorgar acceso al Panel de Control.
3. **RF-03 Registro de Reportes Operativos:** El sistema debe permitir a un usuario ingresar un nuevo reporte indicando la sucursal, el estatus actual y las observaciones.
4. **RF-04 Registro de Ventas:** El sistema debe permitir el ingreso de nuevas ventas asociando sucursal, categoría y monto.
5. **RF-05 Visualización de Dashboard:** El sistema debe presentar un panel de control con:
    - Lista de reportes operativos recientes.
    - Lista de ventas recientes.
    - Métricas consolidadas (Total de reportes, % de Efectividad, Alertas).
6. **RF-06 Gráficos de Datos:** El sistema debe proveer una API interna que sirva datos agrupados por estatus para renderizar una gráfica visual en el Dashboard.
7. **RF-07 Exportación a Excel:** El sistema debe permitir la descarga de un archivo Excel que contenga:
    - Pestaña de Auditoría Operativa.
    - Pestaña de Historial de Ventas.
    - Tabla Dinámica de Ventas.
    - Métricas de Alertas con una gráfica nativa incrustada.
8. **RF-08 Filtrado de Exportación:** La función de exportación debe permitir filtrar los datos por estatus ("Todos", "Normal", "Alerta").
