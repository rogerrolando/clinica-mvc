from models import db, Medico, Paciente, Consulta
from datetime import datetime

# ---------- MÉDICOS ----------
def obtener_medicos():
    return Medico.query.all()

def obtener_medico_por_id(id_medico):
    return Medico.query.get_or_404(id_medico)

def registrar_medico(datos):
    nuevo = Medico(**datos)
    db.session.add(nuevo)
    db.session.commit()
    return nuevo

def actualizar_medico(id_medico, datos):
    medico = obtener_medico_por_id(id_medico)
    for key, value in datos.items():
        setattr(medico, key, value)
    db.session.commit()
    return medico

def eliminar_medico(id_medico):
    medico = obtener_medico_por_id(id_medico)
    db.session.delete(medico)
    db.session.commit()

# ---------- PACIENTES ----------
def obtener_pacientes():
    return Paciente.query.all()

def obtener_paciente_por_id(id_paciente):
    return Paciente.query.get_or_404(id_paciente)

def registrar_paciente(datos):
    nuevo = Paciente(**datos)
    db.session.add(nuevo)
    db.session.commit()
    return nuevo

def actualizar_paciente(id_paciente, datos):
    paciente = obtener_paciente_por_id(id_paciente)
    for key, value in datos.items():
        setattr(paciente, key, value)
    db.session.commit()
    return paciente

def eliminar_paciente(id_paciente):
    paciente = obtener_paciente_por_id(id_paciente)
    db.session.delete(paciente)
    db.session.commit()

# ---------- CONSULTAS ----------
def obtener_consultas():
    return Consulta.query.all()

def obtener_consulta_por_id(id_consulta):
    return Consulta.query.get_or_404(id_consulta)

def registrar_consulta(datos):
    # datos incluye fecha, diagnostico, tratamiento, id_medico, id_paciente
    nueva = Consulta(**datos)
    db.session.add(nueva)
    db.session.commit()
    return nueva

def actualizar_consulta(id_consulta, datos):
    consulta = obtener_consulta_por_id(id_consulta)
    for key, value in datos.items():
        setattr(consulta, key, value)
    db.session.commit()
    return consulta

def eliminar_consulta(id_consulta):
    consulta = obtener_consulta_por_id(id_consulta)
    db.session.delete(consulta)
    db.session.commit()

def consultas_por_rango_fecha(fecha_inicio, fecha_fin):
    return Consulta.query.filter(Consulta.fecha.between(fecha_inicio, fecha_fin)).order_by(Consulta.fecha).all()