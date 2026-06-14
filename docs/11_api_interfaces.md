# API e Interfaces

El sistema expone una interfaz REST parcial e interfaces tradicionales de envío de formularios HTTP.

## 1. Endpoints de Formularios (Consumo Interno)

* **URL:** `/autenticar`
  * **Método:** `POST`
  * **Payload (x-www-form-urlencoded):** `usuario`, `contrasena`
  * **Respuesta:** Redirección HTTP (302) a `/panel` o error en HTML.

* **URL:** `/enviar-reporte`
  * **Método:** `POST`
  * **Payload (x-www-form-urlencoded):** `punto_venta`, `estatus`, `observaciones`
  * **Respuesta:** Redirección HTTP (302) a `/panel`.

* **URL:** `/registrar-venta`
  * **Método:** `POST`
  * **Payload (x-www-form-urlencoded):** `punto_venta_venta`, `categoria`, `monto`
  * **Respuesta:** Redirección HTTP (302) a `/panel`.

## 2. Endpoints de Datos (API REST)

* **URL:** `/api/datos-grafica`
  * **Método:** `GET`
  * **Descripción:** Extrae el volumen de reportes agrupados por estado para renderizar gráficos en el frontend.
  * **Respuesta (JSON):**
    ```json
    {
      "labels": ["Operando Normal", "Incidencia Comercial", "Precios Desactualizados", "Sin Datos Cargados"],
      "valores": [4, 1, 0, 2]
    }
    ```

## 3. Endpoints de Exportación

* **URL:** `/exportar-excel`
  * **Método:** `GET`
  * **Parámetros de Query (Opcionales):** `estatus` (Valores: 'Todos', 'Normal', 'Alerta').
  * **Descripción:** Genera un archivo `.xlsx` dinámico basado en los datos almacenados.
  * **Respuesta:** Archivo binario (tipo MIME: `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`).
