# Plan de Pruebas

## Estrategia General

El proyecto se probará principalmente a través de validaciones manuales (Pruebas Funcionales) simulando el flujo de usuario real.

## Casos de Prueba (CP)

### CP-01: Autenticación Exitosa
- **Precondición:** Servidor ejecutándose.
- **Pasos:**
  1. Ir a la ruta `/`.
  2. Ingresar "admin" y "1234".
  3. Clic en el botón de ingresar.
- **Resultado Esperado:** Redirección exitosa a `/panel`.

### CP-02: Envío de Reporte Operativo
- **Precondición:** Estar autenticado y en `/panel`.
- **Pasos:**
  1. Llenar campo de sucursal con "Tienda Centro".
  2. Seleccionar estatus "Operando Normal".
  3. Escribir observaciones y enviar formulario.
- **Resultado Esperado:** La tabla de "Historial de Operaciones" debe mostrar el nuevo registro en la primera fila. Las métricas (KPIs) se deben recalcular automáticamente (Total y Efectividad).

### CP-03: Exportación a Excel (Prueba de Estabilidad)
- **Precondición:** Tener al menos 2 reportes y 2 ventas registradas.
- **Pasos:**
  1. Seleccionar filtro "Todos" en la sección de descarga.
  2. Clic en "Exportar".
  3. Abrir el archivo `.xlsx` descargado en Microsoft Excel.
- **Resultado Esperado:** 
  - El archivo no debe mostrar advertencias de "archivo corrupto" al abrir.
  - La gráfica de pastel debe estar visible en la pestaña "Métricas de Alertas".
  - Los filtros automáticos deben estar aplicados en los encabezados.
