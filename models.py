from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Medico(db.Model):
    __tablename__ = 'medicos'
    id_medico = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    especialidad = db.Column(db.String(100), nullable=False)
    telefono = db.Column(db.String(20))
    correo = db.Column(db.String(100), unique=True)

    consultas = db.relationship('Consulta', back_populates='medico', cascade='all, delete-orphan')

    def __repr__(self):
        return f"<Medico {self.nombre}>"

class Paciente(db.Model):
    __tablename__ = 'pacientes'
    id_paciente = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    edad = db.Column(db.Integer)
    direccion = db.Column(db.String(200))
    telefono = db.Column(db.String(20))

    consultas = db.relationship('Consulta', back_populates='paciente', cascade='all, delete-orphan')

    def __repr__(self):
        return f"<Paciente {self.nombre}>"

class Consulta(db.Model):
    __tablename__ = 'consultas'
    id_consulta = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.DateTime, nullable=False, default=datetime.now)
    diagnostico = db.Column(db.Text, nullable=False)
    tratamiento = db.Column(db.Text)

    id_medico = db.Column(db.Integer, db.ForeignKey('medicos.id_medico'), nullable=False)
    id_paciente = db.Column(db.Integer, db.ForeignKey('pacientes.id_paciente'), nullable=False)

    medico = db.relationship('Medico', back_populates='consultas')
    paciente = db.relationship('Paciente', back_populates='consultas')

    def __repr__(self):
        return f"<Consulta {self.id_consulta} - {self.fecha.date()}>"