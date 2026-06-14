from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import uuid

db = SQLAlchemy()

class ReporteTienda(db.Model):
    __tablename__ = 'reportes_monitoreo'
    
    # Campos estructurados de la base de datos
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    punto_venta = db.Column(db.String(100), nullable=False)
    estatus = db.Column(db.String(50), nullable=False)
    observaciones = db.Column(db.Text, nullable=True)
    fecha_registro = db.Column(db.DateTime, default=datetime.now)

    def ordenar_a_diccionario(self):
        """Convierte el objeto de la base de datos a un diccionario para la API."""
        return {
            "id": self.id[:8],  # Mostramos solo un hash corto en la interfaz
            "punto_venta": self.punto_venta,
            "estatus": self.estatus,
            "observaciones": self.observaciones,
            "fecha": self.fecha_registro.strftime('%d/%m/%Y %I:%M %p')
        }