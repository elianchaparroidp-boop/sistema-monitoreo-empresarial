# Objetivos y Alcance

## Objetivo General

Implementar un "Sistema de Monitoreo Empresarial" web que centralice el registro, seguimiento y análisis de los reportes operativos y de ventas de distintas sucursales, optimizando la toma de decisiones gerenciales mediante un panel en tiempo real y exportación de reportes dinámicos.

## Objetivos Específicos

1. Proveer un sistema de autenticación básico basado en roles (Administrador / Operador).
2. Facilitar la carga de reportes de estatus e incidencias desde los puntos de venta.
3. Permitir el registro de ventas clasificadas por categoría y sucursal.
4. Mostrar un Dashboard interactivo con indicadores clave de rendimiento (KPIs), gráficas y listados actualizados de los reportes y ventas.
5. Implementar un motor de exportación a Excel que genere reportes gerenciales con tablas dinámicas y gráficas nativas.

## Alcance del Proyecto

* **Incluye:** 
  - Interfaz web responsiva para uso desde computadoras y dispositivos móviles.
  - Base de datos relacional (SQLite) para el almacenamiento histórico de incidencias y ventas.
  - Visualización de datos (Dashboard) exclusiva para el personal administrativo/supervisores.
  - Sistema de exportación de datos a formatos de hoja de cálculo con múltiples pestañas y filtros preconfigurados.
  
* **No Incluye:**
  - Integración directa (APIs) con los sistemas de punto de venta (POS) existentes (el ingreso es manual en esta fase).
  - Manejo de inventarios de productos en detalle a nivel de SKU (solo categorías).
  - Recuperación de contraseña automatizada vía correo electrónico (en la fase inicial).
