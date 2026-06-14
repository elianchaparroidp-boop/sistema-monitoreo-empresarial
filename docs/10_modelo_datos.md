# Modelo de Datos

La base de datos actual está gestionada por SQLAlchemy sobre SQLite. El esquema consiste de dos tablas principales:

## Entidad: `reportes_operaciones` (Modelo `ReporteTienda`)

Esta tabla almacena los estados operativos informados por los puntos de venta.

| Campo | Tipo de Dato | Llave | Descripción |
| :--- | :--- | :--- | :--- |
| `id` | `String(36)` | PK | Identificador único (UUID de 8 caracteres). |
| `punto_venta` | `String(100)` | | Nombre de la sucursal o punto de venta. |
| `estatus` | `String(50)` | | Estado actual (Ej. "Operando Normal"). |
| `observaciones` | `Text` | | Comentarios adicionales del operador. |
| `fecha_registro` | `DateTime` | | Fecha y hora exacta de la inserción. |

## Entidad: `ventas_sucursales` (Modelo `VentaSucursal`)

Esta tabla almacena las transacciones monetarias o los cierres de ventas categorizados.

| Campo | Tipo de Dato | Llave | Descripción |
| :--- | :--- | :--- | :--- |
| `id` | `Integer` | PK | Identificador autoincremental de la venta. |
| `punto_venta` | `String(100)` | | Nombre de la sucursal o punto de venta. |
| `categoria` | `String(50)` | | Clasificación del producto o servicio vendido. |
| `monto` | `Float` | | Cantidad monetaria ingresada. |
| `fecha_venta` | `DateTime` | | Fecha y hora de la transacción. |

## Relaciones
Actualmente, el modelo es plano sin claves foráneas (FK) forzadas entre tablas, dado que "punto_venta" se utiliza como una cadena de texto libre en lugar de referenciar a un catálogo maestro de sucursales. En fases futuras, se recomienda extraer una entidad `Sucursales` y establecer relaciones 1 a N.
