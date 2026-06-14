# Casos de Uso

## CU-01: Iniciar Sesión
**Actor Principal:** Administrador / Supervisor.
**Descripción:** El usuario ingresa sus credenciales en la pantalla de login para acceder al Panel de Control.
**Flujo Principal:**
1. El usuario navega a la raíz (`/`).
2. El sistema muestra el formulario de inicio de sesión.
3. El usuario ingresa `usuario` y `contraseña`.
4. El sistema valida las credenciales.
5. Si son correctas, redirige a `/panel`.
**Flujo Alternativo:** Si las credenciales son incorrectas, muestra "Acceso denegado" y permite regresar.

## CU-02: Enviar Reporte Operativo
**Actor Principal:** Operador de Punto de Venta.
**Descripción:** El usuario registra el estado actual de una sucursal y añade observaciones.
**Flujo Principal:**
1. En el formulario correspondiente, el usuario ingresa el nombre del punto de venta, selecciona el estatus y escribe observaciones.
2. El usuario envía el formulario (`/enviar-reporte`).
3. El sistema guarda la información en la base de datos (tabla `reportes_operaciones`) generando un ID único.
4. El sistema recarga el Panel para reflejar el nuevo dato.

## CU-03: Registrar Venta
**Actor Principal:** Operador de Punto de Venta.
**Descripción:** El usuario reporta las ventas generadas agrupadas por categoría.
**Flujo Principal:**
1. En el formulario de ventas, el usuario ingresa la sucursal, la categoría y el monto vendido.
2. Envía el formulario (`/registrar-venta`).
3. El sistema guarda la información en la tabla `ventas_sucursales`.
4. El sistema recarga la vista para mostrar los totales actualizados.

## CU-04: Exportar Reporte Gerencial a Excel
**Actor Principal:** Administrador / Supervisor.
**Descripción:** El usuario genera un reporte detallado en Excel.
**Flujo Principal:**
1. El usuario selecciona un filtro (Todos, Normal, Alerta) y hace clic en "Exportar".
2. El sistema consulta las tablas correspondientes.
3. El sistema formatea las hojas de cálculo, inyecta la tabla dinámica y el gráfico nativo.
4. El usuario recibe un archivo `.xlsx` descargable.
