from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Medico, Paciente, Consulta
from controllers import *
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///clinica.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'clave-secreta-para-mensajes-flash'

db.init_app(app)

# Crear tablas al iniciar (dentro del contexto)
with app.app_context():
    db.create_all()

# ---------- RUTAS PRINCIPALES ----------
@app.route('/')
def index():
    return render_template('index.html')

# ---------- MÉDICOS ----------
@app.route('/medicos')
def listar_medicos():
    medicos = obtener_medicos()
    return render_template('medicos/listar.html', medicos=medicos)

@app.route('/medicos/registrar', methods=['GET', 'POST'])
def registrar_medico_view():
    if request.method == 'POST':
        datos = {
            'nombre': request.form['nombre'],
            'especialidad': request.form['especialidad'],
            'telefono': request.form.get('telefono', ''),
            'correo': request.form.get('correo', '')
        }
        if not datos['nombre'] or not datos['especialidad']:
            flash('Nombre y especialidad son obligatorios', 'danger')
        else:
            registrar_medico(datos)
            flash('Médico registrado correctamente', 'success')
            return redirect(url_for('listar_medicos'))
    return render_template('medicos/registrar.html')

@app.route('/medicos/editar/<int:id>', methods=['GET', 'POST'])
def editar_medico_view(id):
    medico = obtener_medico_por_id(id)
    if request.method == 'POST':
        datos = {
            'nombre': request.form['nombre'],
            'especialidad': request.form['especialidad'],
            'telefono': request.form.get('telefono', ''),
            'correo': request.form.get('correo', '')
        }
        if not datos['nombre'] or not datos['especialidad']:
            flash('Nombre y especialidad son obligatorios', 'danger')
        else:
            actualizar_medico(id, datos)
            flash('Médico actualizado correctamente', 'success')
            return redirect(url_for('listar_medicos'))
    return render_template('medicos/editar.html', medico=medico)

@app.route('/medicos/eliminar/<int:id>')
def eliminar_medico_view(id):
    eliminar_medico(id)
    flash('Médico eliminado (y sus consultas en cascada)', 'warning')
    return redirect(url_for('listar_medicos'))

# ---------- PACIENTES (similar) ----------
@app.route('/pacientes')
def listar_pacientes():
    pacientes = obtener_pacientes()
    return render_template('pacientes/listar.html', pacientes=pacientes)

@app.route('/pacientes/registrar', methods=['GET', 'POST'])
def registrar_paciente_view():
    if request.method == 'POST':
        datos = {
            'nombre': request.form['nombre'],
            'edad': request.form.get('edad', 0),
            'direccion': request.form.get('direccion', ''),
            'telefono': request.form.get('telefono', '')
        }
        if not datos['nombre']:
            flash('El nombre del paciente es obligatorio', 'danger')
        else:
            registrar_paciente(datos)
            flash('Paciente registrado correctamente', 'success')
            return redirect(url_for('listar_pacientes'))
    return render_template('pacientes/registrar.html')

@app.route('/pacientes/editar/<int:id>', methods=['GET', 'POST'])
def editar_paciente_view(id):
    paciente = obtener_paciente_por_id(id)
    if request.method == 'POST':
        datos = {
            'nombre': request.form['nombre'],
            'edad': request.form.get('edad', 0),
            'direccion': request.form.get('direccion', ''),
            'telefono': request.form.get('telefono', '')
        }
        if not datos['nombre']:
            flash('El nombre es obligatorio', 'danger')
        else:
            actualizar_paciente(id, datos)
            flash('Paciente actualizado correctamente', 'success')
            return redirect(url_for('listar_pacientes'))
    return render_template('pacientes/editar.html', paciente=paciente)

@app.route('/pacientes/eliminar/<int:id>')
def eliminar_paciente_view(id):
    eliminar_paciente(id)
    flash('Paciente eliminado (y sus consultas en cascada)', 'warning')
    return redirect(url_for('listar_pacientes'))

# ---------- CONSULTAS ----------
@app.route('/consultas')
def listar_consultas():
    consultas = obtener_consultas()
    return render_template('consultas/listar.html', consultas=consultas)

@app.route('/consultas/registrar', methods=['GET', 'POST'])
def registrar_consulta_view():
    if request.method == 'POST':
        try:
            fecha = datetime.strptime(request.form['fecha'], '%Y-%m-%d')
        except:
            fecha = datetime.now()
        datos = {
            'fecha': fecha,
            'diagnostico': request.form['diagnostico'],
            'tratamiento': request.form.get('tratamiento', ''),
            'id_medico': request.form['id_medico'],
            'id_paciente': request.form['id_paciente']
        }
        if not datos['diagnostico'] or not datos['id_medico'] or not datos['id_paciente']:
            flash('Diagnóstico, médico y paciente son obligatorios', 'danger')
        else:
            registrar_consulta(datos)
            flash('Consulta registrada correctamente', 'success')
            return redirect(url_for('listar_consultas'))
    medicos = obtener_medicos()
    pacientes = obtener_pacientes()
    return render_template('consultas/registrar.html', medicos=medicos, pacientes=pacientes)

@app.route('/consultas/editar/<int:id>', methods=['GET', 'POST'])
def editar_consulta_view(id):
    consulta = obtener_consulta_por_id(id)
    if request.method == 'POST':
        try:
            fecha = datetime.strptime(request.form['fecha'], '%Y-%m-%d')
        except:
            fecha = consulta.fecha
        datos = {
            'fecha': fecha,
            'diagnostico': request.form['diagnostico'],
            'tratamiento': request.form.get('tratamiento', ''),
            'id_medico': request.form['id_medico'],
            'id_paciente': request.form['id_paciente']
        }
        if not datos['diagnostico'] or not datos['id_medico'] or not datos['id_paciente']:
            flash('Diagnóstico, médico y paciente son obligatorios', 'danger')
        else:
            actualizar_consulta(id, datos)
            flash('Consulta actualizada correctamente', 'success')
            return redirect(url_for('listar_consultas'))
    medicos = obtener_medicos()
    pacientes = obtener_pacientes()
    return render_template('consultas/editar.html', consulta=consulta, medicos=medicos, pacientes=pacientes)

@app.route('/consultas/eliminar/<int:id>')
def eliminar_consulta_view(id):
    eliminar_consulta(id)
    flash('Consulta eliminada', 'warning')
    return redirect(url_for('listar_consultas'))

# ---------- EXTRA: FILTRO POR FECHA ----------
@app.route('/consultas/filtrar', methods=['GET', 'POST'])
def filtrar_consultas():
    consultas = []
    if request.method == 'POST':
        fecha_inicio = datetime.strptime(request.form['fecha_inicio'], '%Y-%m-%d')
        fecha_fin = datetime.strptime(request.form['fecha_fin'], '%Y-%m-%d')
        consultas = consultas_por_rango_fecha(fecha_inicio, fecha_fin)
        flash(f'Mostrando {len(consultas)} consultas entre {fecha_inicio.date()} y {fecha_fin.date()}', 'info')
    return render_template('consultas/filtrar_fecha.html', consultas=consultas)

if __name__ == '__main__':
    app.run(debug=True)