from flask import Flask, render_template, request, redirect, url_for, jsonify, send_file, session, abort
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import pandas as pd
import io
import uuid

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart import PieChart, Reference

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///corporativo_avanzado.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# LLAVE SECRETA: Requerida por Flask para cifrar las cookies de sesión
app.secret_key = 'sistema_monitoreo_llave_secreta_segura_123'

db = SQLAlchemy(app)

# ==========================================================================
# MODELOS DE BASE DE DATOS SQL
# ==========================================================================
class ReporteTienda(db.Model):
    __tablename__ = 'reportes_operaciones'
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4())[:8])
    punto_venta = db.Column(db.String(100), nullable=False)
    estatus = db.Column(db.String(50), nullable=False)
    observaciones = db.Column(db.Text, nullable=True)
    fecha_registro = db.Column(db.DateTime, default=datetime.now)

class VentaSucursal(db.Model):
    __tablename__ = 'ventas_sucursales'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    punto_venta = db.Column(db.String(100), nullable=False)
    categoria = db.Column(db.String(50), nullable=False)
    monto = db.Column(db.Float, nullable=False)
    fecha_venta = db.Column(db.DateTime, default=datetime.now)

class Usuario(db.Model):
    __tablename__ = 'usuarios_sistema'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(100), nullable=False)
    usuario_login = db.Column(db.String(50), unique=True, nullable=False)
    contrasena = db.Column(db.String(100), nullable=False, default="1234")
    rol = db.Column(db.String(30), nullable=False) 
    fecha_creacion = db.Column(db.DateTime, default=datetime.now)

class Configuracion(db.Model):
    __tablename__ = 'configuraciones_empresa'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre_empresa = db.Column(db.String(100), nullable=False)
    frecuencia_monitoreo = db.Column(db.String(50), nullable=False)
    alertas_criticas = db.Column(db.String(10), nullable=False)
    fecha_actualizacion = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

class TicketSoporte(db.Model):
    __tablename__ = 'tickets_soporte'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    asunto = db.Column(db.String(150), nullable=False)
    descripcion = db.Column(db.Text, nullable=False)
    prioridad = db.Column(db.String(30), nullable=False)
    fecha_ticket = db.Column(db.DateTime, default=datetime.now)

with app.app_context():
    db.create_all()

def obtener_datos_peticion():
    if request.is_json:
        return request.get_json()
    return request.form

# ==========================================================================
# FLUJO DE AUTENTICACIÓN CON MAPEO INTELIGENTE DE CARGOS
# ==========================================================================
@app.route('/')
def login():
    return render_template('login.html')

@app.route('/autenticar', methods=['POST'])
def autenticar():
    datos = obtener_datos_peticion()
    
    usuario_input = datos.get('usuario') or datos.get('usuario_login')
    contrasena_input = datos.get('contrasena') or datos.get('password')

    if usuario_input: usuario_input = usuario_input.strip()
    if contrasena_input: contrasena_input = contrasena_input.strip()

    # 1. Administrador Maestro de respaldo incorporado
    if usuario_input == "admin" and contrasena_input == "1234":
        session['usuario'] = 'admin'
        session['rol'] = 'Administrador'
        if request.is_json:
            return jsonify({"status": "success", "rol": "Administrador"}), 200
        return redirect(url_for('panel_administrador'))
    
    # 2. Validación y Mapeo Dinámico desde Base de Datos
    usuario_db = Usuario.query.filter_by(usuario_login=usuario_input, contrasena=contrasena_input).first()
    
    if usuario_db:
        session['usuario'] = usuario_db.usuario_login
        session['nombre'] = usuario_db.nombre
        
        # 🧠 EQUIVALENCIAS DE ROLES: Vincula nombres personalizados con las rutas del sistema
        rol_raw = usuario_db.rol.strip().lower()
        
        if "admin" in rol_raw:
            rol_normalizado = 'Administrador'
        elif "coordinador" in rol_raw or "supervisor" in rol_raw or "auditor" in rol_raw:
            rol_normalizado = 'Coordinador'  # Redirige a la interfaz de control y analítica corporativa
        elif "merchandiser" in rol_raw or "promotor" in rol_raw or "vendedor" in rol_raw:
            rol_normalizado = 'Merchandiser' # Redirige al módulo operativo de carga de datos
        else:
            rol_normalizado = usuario_db.rol.strip().capitalize()
            
        session['rol'] = rol_normalizado 

        if request.is_json:
            return jsonify({"status": "success", "rol": rol_normalizado}), 200

        # Redirección final a las pasarelas visuales creadas
        if rol_normalizado == 'Administrador':
            return redirect(url_for('panel_administrador'))
        elif rol_normalizado == 'Coordinador':
            return redirect(url_for('panel_coordinador'))
        elif rol_normalizado == 'Merchandiser':
            return redirect(url_for('panel_merchandiser'))
        else:
            return f"<h3>Error: El rol '{usuario_db.rol}' no está homologado en el sistema. <a href='/'>Regresar</a></h3>", 400
    
    if request.is_json:
        return jsonify({"status": "error", "message": "Credenciales inválidas"}), 401
    return "<h3>Acceso denegado. Credenciales incorrectas o el usuario no existe. <a href='/'>Regresar</a></h3>", 401

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# ==========================================================================
# RUTAS DE VISTAS INDEPENDIENTES POR CARGO
# ==========================================================================
@app.route('/panel/administrador')
def panel_administrador():
    if session.get('rol') != 'Administrador': abort(403) 
        
    reportes = ReporteTienda.query.order_by(ReporteTienda.fecha_registro.desc()).all()
    ventas = VentaSucursal.query.order_by(VentaSucursal.fecha_venta.desc()).all()
    usuarios = Usuario.query.all()
    tickets = TicketSoporte.query.all()
    config = Configuracion.query.order_by(Configuracion.id.desc()).first()
    
    total = len(reportes)
    normales = sum(1 for r in reportes if r.estatus == 'Operando Normal')
    metricas = {
        "total": total, "normales": normales, "alertas": total - normales,
        "efectividad": f"{round((normales/total*100), 1) if total > 0 else 100.0}%"
    }
    return render_template('admin.html', reportes=reportes, ventas=ventas, usuarios=usuarios, tickets=tickets, config=config, metricas=metricas)

@app.route('/panel/coordinador')
def panel_coordinador():
    # Permitir el acceso tanto a Administradores como a roles homologados como Coordinadores
    if session.get('rol') not in ['Administrador', 'Coordinador']: abort(403)
        
    reportes = ReporteTienda.query.order_by(ReporteTienda.fecha_registro.desc()).all()
    ventas = VentaSucursal.query.order_by(VentaSucursal.fecha_venta.desc()).all()
    tickets = TicketSoporte.query.all()
    
    total = len(reportes)
    normales = sum(1 for r in reportes if r.estatus == 'Operando Normal')
    metricas = {
        "total": total, "normales": normales, "alertas": total - normales,
        "efectividad": f"{round((normales/total*100), 1) if total > 0 else 100.0}%"
    }
    return render_template('coordinador.html', reportes=reportes, ventas=ventas, tickets=tickets, metricas=metricas)

@app.route('/panel/merchandiser')
def panel_merchandiser():
    if not session.get('rol'): return redirect(url_for('login'))
    return render_template('merchandiser.html')

# ==========================================================================
# ENDPOINTS OPERATIVOS Y CREACIÓN
# ==========================================================================
@app.route('/crear-usuario', methods=['POST'])
def crear_usuario():
    if session.get('rol') != 'Administrador':
        return jsonify({"status": "error", "message": "Operación prohibida"}), 403
        
    datos = obtener_datos_peticion()
    nombre = datos.get('nombre')
    usuario_login = datos.get('usuario_login') or datos.get('usuario')
    contrasena = datos.get('contrasena') or datos.get('password') or "1234"
    rol = datos.get('rol')
    
    if usuario_login: usuario_login = usuario_login.strip()
    if contrasena: contrasena = contrasena.strip()
    if rol: rol = rol.strip()

    if not usuario_login or not rol:
        return "<h3>Error: El nombre de usuario y el rol son requeridos. <a href='/panel/administrador'>Regresar</a></h3>", 400

    nuevo_user = Usuario(nombre=nombre, usuario_login=usuario_login, contrasena=contrasena, rol=rol)
    db.session.add(nuevo_user)
    db.session.commit()
    
    if request.is_json: return jsonify({"status": "success"}), 201
    return redirect(url_for('panel_administrador'))

@app.route('/enviar-reporte', methods=['POST'])
def enviar_reporte():
    if not session.get('rol'): return abort(401)
    datos = obtener_datos_peticion()
    nuevo = ReporteTienda(punto_venta=datos.get('punto_venta'), estatus=datos.get('estatus'), observaciones=datos.get('observaciones'))
    db.session.add(nuevo)
    db.session.commit()
    return redirect(request.referrer or url_for('login'))

@app.route('/registrar-venta', methods=['POST'])
def registrar_venta():
    if not session.get('rol'): return abort(401)
    datos = obtener_datos_peticion()
    monto_raw = datos.get('monto')
    nueva_venta = VentaSucursal(punto_venta=datos.get('punto_venta_venta') or datos.get('punto_venta'), categoria=datos.get('categoria'), monto=float(monto_raw) if monto_raw else 0.0)
    db.session.add(nueva_venta)
    db.session.commit()
    return redirect(request.referrer or url_for('login'))

@app.route('/guardar-configuracion', methods=['POST'])
def guardar_configuracion():
    if session.get('rol') != 'Administrador': return abort(403)
    datos = obtener_datos_peticion()
    nueva_config = Configuracion(nombre_empresa=datos.get('nombre_empresa'), frecuencia_monitoreo=datos.get('frecuencia_monitoreo'), alertas_criticas=datos.get('alertas_criticas', 'Inactivo'))
    db.session.add(nueva_config)
    db.session.commit()
    return redirect(url_for('panel_administrador'))

@app.route('/enviar-ticket', methods=['POST'])
def enviar_ticket():
    if not session.get('rol'): return abort(401)
    datos = obtener_datos_peticion()
    nuevo_ticket = TicketSoporte(asunto=datos.get('asunto'), descripcion=datos.get('descripcion'), prioridad=datos.get('prioridad'))
    db.session.add(nuevo_ticket)
    db.session.commit()
    return redirect(request.referrer or url_for('login'))

# ==========================================================================
# MOTOR EXPORTADOR EXCEL
# ==========================================================================
@app.route('/exportar-excel')
def exportar_excel():
    if session.get('rol') not in ['Administrador', 'Coordinador']: return abort(403)
    filtro_estatus = request.args.get('estatus', 'Todos')
    query_op = ReporteTienda.query
    if filtro_estatus != 'Todos':
        if filtro_estatus == 'Normal': query_op = query_op.filter(ReporteTienda.estatus == 'Operando Normal')
        elif filtro_estatus == 'Alerta': query_op = query_op.filter(ReporteTienda.estatus != 'Operando Normal')
            
    reportes = query_op.all()
    status_counts = {"Operando Normal": 0, "Incidencia Comercial": 0, "Precios Desactualizados": 0, "Sin Datos Cargados": 0}
    for r in ReporteTienda.query.all():
        if r.estatus in status_counts: status_counts[r.estatus] += 1
            
    df_resumen_kpi = pd.DataFrame([{"Métrica Estatus": k, "Cantidad": v} for k, v in status_counts.items()])
    df_ops = pd.DataFrame([{"ID Registro": f"#{r.id}", "Fecha": r.fecha_registro.strftime('%Y-%m-%d %H:%M'), "Punto de Venta": r.punto_venta, "Estado Crítico": r.estatus, "Comentarios de Inspección": r.observaciones} for r in reportes]) if reportes else pd.DataFrame(columns=["Aviso"], data=[["No hay registros"]])
    ventas = VentaSucursal.query.all()
    df_ventas = pd.DataFrame([{"Fecha": v.fecha_venta.strftime('%Y-%m-%d'), "Sucursal": v.punto_venta, "Categoría": v.categoria, "Monto ($)": v.monto} for v in ventas]) if ventas else pd.DataFrame(columns=["Fecha", "Sucursal", "Categoría", "Monto ($)"])

    df_pivot = pd.DataFrame()
    if not df_ventas.empty and len(ventas) > 0:
        df_pivot = pd.pivot_table(df_ventas, values='Monto ($)', index=['Sucursal'], columns=['Categoría'], aggfunc='sum', fill_value=0, margins=True, margins_name='Total General').reset_index()

    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df_ops.to_excel(writer, index=False, sheet_name='Auditoría Operativa')
        df_ventas.to_excel(writer, index=False, sheet_name='Historial de Ventas')
        if not df_pivot.empty: df_pivot.to_excel(writer, index=False, sheet_name='Tabla Dinámica Ventas')
        df_resumen_kpi.to_excel(writer, index=False, sheet_name='Métricas de Alertas')

    output.seek(0)
    wb = openpyxl.load_workbook(output)
    fill_header = PatternFill(start_color="1E293B", end_color="1E293B", fill_type="solid")
    font_header = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
    font_body = Font(name="Segoe UI", size=11, color="000000")
    align_center = Alignment(horizontal="center", vertical="center")
    thin_side = Side(border_style="thin", color="CBD5E1")
    border_data = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)

    for name in wb.sheetnames:
        ws = wb[name]
        ws.views.sheetView[0].showGridLines = True
        max_col_letter = get_column_letter(ws.max_column)
        ws.auto_filter.ref = f"A1:{max_col_letter}{max(ws.max_row, 1)}"
        for row in ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=1, max_col=ws.max_column):
            for cell in row:
                cell.border = border_data
                if cell.row == 1:
                    cell.fill = fill_header; cell.font = font_header; cell.alignment = align_center
                else:
                    cell.font = font_body
                    if isinstance(cell.value, (int, float)) and cell.column > 1 and name != 'Métricas de Alertas':
                        cell.number_format = '"$"#,##0.00'
        for col in ws.columns:
            max_len = max(len(str(cell.value or '')) for cell in col)
            ws.column_dimensions[get_column_letter(col[0].column)].width = max(max_len + 4, 14)

    if 'Métricas de Alertas' in wb.sheetnames:
        ws_kpi = wb['Métricas de Alertas']; chart = PieChart(); chart.title = "Distribución Operativa de Alertas (KPI)"; chart.style = 10
        chart.add_data(Reference(ws_kpi, min_col=2, min_row=1, max_row=4), titles_from_data=True)
        chart.set_categories(Reference(ws_kpi, min_col=1, min_row=2, max_row=4))
        chart.width = 14; chart.height = 10; ws_main = wb['Auditoría Operativa']
        ws_main.add_chart(chart, f"{get_column_letter(ws_main.max_column + 2)}2")

    final_output = io.BytesIO(); wb.save(final_output); final_output.seek(0)
    return send_file(final_output, mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", as_attachment=True, download_name="Reporte_Gerencial.xlsx")

# ==========================================================================
# DIAGNÓSTICO
# ==========================================================================
@app.route('/ver-usuarios-db')
def ver_usuarios_db():
    usuarios = Usuario.query.all()
    lista_usuarios = []
    for u in usuarios:
        lista_usuarios.append({
            "id": u.id, "nombre": u.nombre, "usuario_login": u.usuario_login, "contrasena": u.contrasena, "rol": u.rol
        })
    return jsonify(lista_usuarios)

if __name__ == '__main__':
    app.run(debug=True)