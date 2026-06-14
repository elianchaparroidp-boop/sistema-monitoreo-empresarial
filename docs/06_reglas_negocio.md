# Reglas de Negocio

1. **RN-01: Identificador Único de Reportes:** Todo reporte operativo generado debe contar con un identificador único alfanumérico (UUID truncado a 8 caracteres) generado de manera automática en el momento de la inserción.
2. **RN-02: Estados Permitidos:** Los estatus operativos de los reportes se categorizan estrictamente en una de las siguientes opciones esperadas para el correcto cálculo de KPIs:
    - Operando Normal
    - Incidencia Comercial
    - Precios Desactualizados
    - Sin Datos Cargados
3. **RN-03: Cálculo de Efectividad Operativa:** El porcentaje de efectividad operativa se calcula dividiendo la cantidad de reportes con estado "Operando Normal" entre el "Total" de reportes, multiplicado por 100. Si no hay reportes, la efectividad es 100.0%.
4. **RN-04: Formato de Montos Financieros:** Todos los montos de ventas mostrados en la interfaz y exportados al Excel deben estar formateados en moneda con dos lugares decimales y separación de miles. En Excel se utilizará el formato `"$"#,##0.00`.
5. **RN-05: Restricción de Filtros en Exportación:** Al solicitar una exportación filtrada por estado "Normal", solo se incluirán reportes de "Operando Normal". El filtro "Alerta" incluirá cualquier estado distinto a "Operando Normal".
