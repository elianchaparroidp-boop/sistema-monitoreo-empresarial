from flask import Flask, render_template, request, redirect, url_for, jsonify, send_file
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

with app.app_context():
    db.create_all()

# ==========================================================================
# CONTROLADORES DE RUTA
# ==========================================================================
@app.route('/')
def login():
    return render_template('login.html')

@app.route('/autenticar', methods=['POST'])
def autenticar():
    if request.form.get('usuario') == "admin" and request.form.get('contrasena') == "1234":
        return redirect(url_for('panel_control'))
    return "<h3>Acceso denegado. <a href='/'>Regresar</a></h3>"

@app.route('/panel')
def panel_control():
    reportes = ReporteTienda.query.order_by(ReporteTienda.fecha_registro.desc()).all()
    lista_reportes = [{
        "id": r.id, "punto_venta": r.punto_venta, "estatus": r.estatus,
        "observaciones": r.observaciones, "fecha": r.fecha_registro.strftime('%d/%m/%Y %I:%M %p')
    } for r in reportes]

    ventas = VentaSucursal.query.order_by(VentaSucursal.fecha_venta.desc()).all()
    lista_ventas = [{
        "punto_venta": v.punto_venta, "categoria": v.categoria, 
        "monto": f"${v.monto:,.2f}", "fecha": v.fecha_venta.strftime('%d/%m/%Y')
    } for v in ventas]

    total = len(lista_reportes)
    normales = sum(1 for r in lista_reportes if r['estatus'] == 'Operando Normal')
    metricas = {
        "total": total, "normales": normales, "alertas": total - normales,
        "efectividad": f"{round((normales/total*100), 1) if total > 0 else 100.0}%"
    }
    return render_template('panel.html', reportes=lista_reportes, ventas=lista_ventas, metricas=metricas)

@app.route('/enviar-reporte', methods=['POST'])
def enviar_reporte():
    nuevo = ReporteTienda(
        punto_venta=request.form.get('punto_venta'),
        estatus=request.form.get('estatus'),
        observaciones=request.form.get('observaciones')
    )
    db.session.add(nuevo)
    db.session.commit()
    return redirect(url_for('panel_control'))

@app.route('/registrar-venta', methods=['POST'])
def registrar_venta():
    nueva_venta = VentaSucursal(
        punto_venta=request.form.get('punto_venta_venta'),
        categoria=request.form.get('categoria'),
        monto=float(request.form.get('monto'))
    )
    db.session.add(nueva_venta)
    db.session.commit()
    return redirect(url_for('panel_control'))

@app.route('/api/datos-grafica')
def datos_grafica():
    reportes = ReporteTienda.query.all()
    status_counts = {"Operando Normal": 0, "Incidencia Comercial": 0, "Precios Desactualizados": 0, "Sin Datos Cargados": 0}
    for r in reportes:
        if r.estatus in status_counts:
            status_counts[r.estatus] += 1
    return jsonify({"labels": list(status_counts.keys()), "valores": list(status_counts.values())})

# ==========================================================================
# ENGINE DE EXPORTACIÓN 100% ESTABLE, ANTIBALAS Y BLINDADO
# ==========================================================================
@app.route('/exportar-excel')
def exportar_excel():
    filtro_estatus = request.args.get('estatus', 'Todos')
    
    query_op = ReporteTienda.query
    if filtro_estatus != 'Todos':
        if filtro_estatus == 'Normal':
            query_op = query_op.filter(ReporteTienda.estatus == 'Operando Normal')
        elif filtro_estatus == 'Alerta':
            query_op = query_op.filter(ReporteTienda.estatus != 'Operando Normal')
            
    reportes = query_op.all()
    
    # Resumen para la gráfica
    status_counts = {"Operando Normal": 0, "Incidencia Comercial": 0, "Precios Desactualizados": 0, "Sin Datos Cargados": 0}
    for r in ReporteTienda.query.all():
        if r.estatus in status_counts:
            status_counts[r.estatus] += 1
            
    df_resumen_kpi = pd.DataFrame([{"Métrica Estatus": k, "Cantidad": v} for k, v in status_counts.items()])

    df_ops = pd.DataFrame([{
        "ID Registro": f"#{r.id}", "Fecha": r.fecha_registro.strftime('%Y-%m-%d %H:%M'),
        "Punto de Venta": r.punto_venta, "Estado Crítico": r.estatus, "Comentarios de Inspección": r.observaciones
    } for r in reportes]) if reportes else pd.DataFrame(columns=["Aviso"], data=[["No hay registros"]])

    ventas = VentaSucursal.query.all()
    df_ventas = pd.DataFrame([{
        "Fecha": v.fecha_venta.strftime('%Y-%m-%d'), "Sucursal": v.punto_venta,
        "Categoría": v.categoria, "Monto ($)": v.monto
    } for v in ventas]) if ventas else pd.DataFrame(columns=["Fecha", "Sucursal", "Categoría", "Monto ($)"])

    df_pivot = pd.DataFrame()
    if not df_ventas.empty and len(ventas) > 0:
        df_pivot = pd.pivot_table(
            df_ventas, values='Monto ($)', index=['Sucursal'], columns=['Categoría'],
            aggfunc='sum', fill_value=0, margins=True, margins_name='Total General'
        ).reset_index()

    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df_ops.to_excel(writer, index=False, sheet_name='Auditoría Operativa')
        df_ventas.to_excel(writer, index=False, sheet_name='Historial de Ventas')
        if not df_pivot.empty:
            df_pivot.to_excel(writer, index=False, sheet_name='Tabla Dinámica Ventas')
        df_resumen_kpi.to_excel(writer, index=False, sheet_name='Métricas de Alertas')

    output.seek(0)
    wb = openpyxl.load_workbook(output)

    fill_header = PatternFill(start_color="1E293B", end_color="1E293B", fill_type="solid")
    font_header = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
    font_body = Font(name="Segoe UI", size=11, color="000000")
    align_center = Alignment(horizontal="center", vertical="center")
    align_left = Alignment(horizontal="left", vertical="center")
    
    thin_side = Side(border_style="thin", color="CBD5E1")
    border_data = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)

    for name in wb.sheetnames:
        ws = wb[name]
        ws.views.sheetView[0].showGridLines = True

        # Filtros automáticos estables nativos
        max_col_letter = get_column_letter(ws.max_column)
        ultima_fila = max(ws.max_row, 1)
        ws.auto_filter.ref = f"A1:{max_col_letter}{ultima_fila}"

        for row in ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=1, max_col=ws.max_column):
            for cell in row:
                cell.border = border_data
                if cell.row == 1:
                    cell.fill = fill_header
                    cell.font = font_header
                    cell.alignment = align_center
                else:
                    cell.font = font_body
                    cell.alignment = align_left
                    if isinstance(cell.value, (int, float)) and cell.column > 1 and name != 'Métricas de Alertas':
                        cell.number_format = '"$"#,##0.00'

        for col in ws.columns:
            max_len = max(len(str(cell.value or '')) for cell in col)
            col_letter = get_column_letter(col[0].column)
            ws.column_dimensions[col_letter].width = max(max_len + 4, 14)

    # --- INYECCIÓN DE LA GRÁFICA NATIVA SIN MANIPULACIÓN DE COLORES INTERNOS (100% COMPATIBLE) ---
    if 'Métricas de Alertas' in wb.sheetnames:
        ws_kpi = wb['Métricas de Alertas']
        
        chart = PieChart()
        chart.title = "Distribución Operativa de Alertas (KPI)"
        chart.style = 10  # Usamos un estilo predefinido súper elegante y limpio de Excel
        
        data = Reference(ws_kpi, min_col=2, min_row=1, max_row=5)
        labels = Reference(ws_kpi, min_col=1, min_row=2, max_row=5)
        
        chart.add_data(data, titles_from_data=True)
        chart.set_categories(labels)
        
        chart.width = 14
        chart.height = 10
        
        ws_main = wb['Auditoría Operativa']
        ws_main.add_chart(chart, f"{get_column_letter(ws_main.max_column + 2)}2")

    final_output = io.BytesIO()
    wb.save(final_output)
    final_output.seek(0)
    
    return send_file(
        final_output,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        as_attachment=True,
        download_name=f"Reporte_Gerencial_{filtro_estatus}.xlsx"
    )

if __name__ == '__main__':
    app.run(debug=True)