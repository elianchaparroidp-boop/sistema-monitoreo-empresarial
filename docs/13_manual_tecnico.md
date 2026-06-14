# Manual Técnico

## Requisitos Previos
- Python 3.9 o superior.
- Gestor de paquetes `pip`.

## Instalación y Configuración

1. **Clonar Repositorio / Acceder a la Carpeta:**
   ```bash
   cd src
   ```

2. **Crear Entorno Virtual (Opcional pero recomendado):**
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En Linux/Mac:
   source venv/bin/activate
   ```

3. **Instalar Dependencias:**
   No hay un `requirements.txt` explícito aún, por lo que debes instalar:
   ```bash
   pip install Flask Flask-SQLAlchemy pandas openpyxl
   ```

4. **Estructura de Base de Datos:**
   La base de datos `corporativo_avanzado.db` se generará automáticamente en el primer arranque mediante la instrucción `db.create_all()` en `app.py`.

5. **Ejecución del Servidor:**
   ```bash
   python app.py
   ```
   El servidor arrancará por defecto en modo `debug` en `http://127.0.0.1:5000/`.

## Modificación del Generador Excel
Si requieres añadir nuevas columnas al Excel, busca la ruta `/exportar-excel` en `app.py`. Modifica los diccionarios dentro de las listas de comprensión para `df_ops` y `df_ventas`. Recuerda que OpenPyXL está configurado para ajustar el ancho automáticamente según el nombre de la columna generada en Pandas.
