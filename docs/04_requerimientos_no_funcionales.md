# Requerimientos No Funcionales

1. **RNF-01 Rendimiento:** El Panel de Control debe cargar en menos de 3 segundos bajo condiciones normales de red. La exportación a Excel, incluyendo los cálculos de la tabla dinámica, debe generarse en un tiempo óptimo (menos de 10 segundos para 5,000 registros).
2. **RNF-02 Seguridad:** 
    - Las contraseñas (aunque simplificadas en esta fase inicial) no deben mostrarse en texto plano en la interfaz.
    - Se debe prevenir el acceso al Dashboard sin autenticación (a implementar en la capa de middleware/sesiones).
3. **RNF-03 Disponibilidad:** El sistema web debe estar disponible 24/7 para permitir la carga continua de reportes en diferentes husos horarios.
4. **RNF-04 Compatibilidad:** La interfaz frontend (HTML/CSS) debe ser compatible con los navegadores modernos (Chrome, Firefox, Safari, Edge) tanto en escritorio como en dispositivos móviles.
5. **RNF-05 Persistencia y Estabilidad:** El motor de base de datos SQLite manejará las conexiones utilizando SQLAlchemy de forma segura (`SQLALCHEMY_TRACK_MODIFICATIONS = False`) para evitar sobrecarga de memoria.
6. **RNF-06 Estabilidad del Exportador:** El generador de Excel debe garantizar la inserción de gráficos nativos (sin manipulación inestable de paletas de color internas), usar celdas con formato correcto, ajustar anchos de columna dinámicamente y habilitar filtros automáticos de manera nativa.
