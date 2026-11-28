from flask_marshmallow import Marshmallow
from flask_sqlalchemy import SQLAlchemy
from marshmallow import fields

db = SQLAlchemy()
ma = Marshmallow()


class Reserva(db.Model):
  __tablename__ = "Reservas"
  id = db.Column(db.Integer, primary_key=True, autoincrement=True)
  nombre = db.Column(db.String(50), nullable=False)
  fecha = db.Column(db.Date, nullable=False)
  hora = db.Column(db.Time, nullable=False)
  cantidad = db.Column(db.Integer, nullable=False)
  sala = db.Column(db.String(50), nullable=False)


class ReservaSchema(ma.Schema):
  id = fields.Int(dump_only=True)
  nombre = fields.Str(required=True)
  fecha = fields.Date(required=True)
  hora = fields.Time(required=True)
  cantidad = fields.Int(required=True)
  sala = fields.Str(required=True)


reserva_schema = ReservaSchema()
reservas_schema = ReservaSchema(many=True)
