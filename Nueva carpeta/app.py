from datetime import datetime
import os
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from models import Reserva, db, ma, reserva_schema, reservas_schema

# 1. Cargar variables de entorno desde .env
load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "clave_secreta_estudio_2026")
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URI", "sqlite:///reservas.db"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# 2. Inicializar base de datos y Marshmallow
db.init_app(app)
ma.init_app(app)

with app.app_context():
  db.create_all()


# Función auxiliar para elegir la sala según la cantidad
def elegir_sala(cantidad):
  if cantidad == 1:
    return "Sala de Estudio Individual (Cubículo A)"
  elif cantidad <= 4:
    return "Sala de Estudio en Grupo Pequeño (Sala B)"
  else:
    return "Sala de Estudio Colaborativo (Sala C)"


# 3. Ruta principal: muestra el formulario
@app.route("/")
def inicio():
  return render_template("index.html")


# 4. Ruta HTML para procesar y guardar la reserva con validación de choque
@app.route("/reservar", methods=["POST"])
def reservar():
  nombre = request.form["nombre"]
  fecha = datetime.strptime(request.form["fecha"], "%Y-%m-%d").date()
  hora = datetime.strptime(request.form["hora"], "%H:%M").time()
  cantidad = int(request.form["cantidad"])
  sala_asignada = elegir_sala(cantidad)

  # Verificar si esa sala ya está ocupada en esa misma fecha y hora
  choque = Reserva.query.filter_by(
      fecha=fecha, hora=hora, sala=sala_asignada
  ).first()

  if choque:
    return (
        f"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8">
            <title>Horario No Disponible</title>
            <link rel="stylesheet" href="/static/styles.css">
        </head>
        <body>
            <div style="font-family: sans-serif; max-width: 500px; margin: 50px auto; padding: 20px; border: 2px solid #e74c3c; border-radius: 8px; background-color: #fdf2f2;">
                <h2 style="color: #c0392b;">⚠️ Horario ya reservado</h2>
                <p>Lo sentimos, <strong>{nombre}</strong>. La <strong>{sala_asignada}</strong> ya está ocupada el <strong>{fecha}</strong> a las <strong>{hora.strftime('%H:%M')}</strong>.</p>
                <p>Por favor, regresa y elige otra hora disponible.</p>
                <a href="/" style="display: inline-block; margin-top: 10px; padding: 10px 15px; background: #c0392b; color: white; text-decoration: none; border-radius: 5px;">Elegir otra hora</a>
            </div>
        </body>
        </html>
        """,
        409,
    )

  # Guardar en la base de datos si está libre
  nueva_reserva = Reserva(
      nombre=nombre,
      fecha=fecha,
      hora=hora,
      cantidad=cantidad,
      sala=sala_asignada,
  )
  db.session.add(nueva_reserva)
  db.session.commit()

  return f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Reserva Confirmada</title>
        <link rel="stylesheet" href="/static/styles.css">
    </head>
    <body>
        <div style="font-family: sans-serif; max-width: 500px; margin: 50px auto; padding: 20px; border: 2px solid #2ecc71; border-radius: 8px; background-color: #f2fdf5;">
            <h2 style="color: #27ae60;">✅ ¡Reserva de estudio confirmada, {nombre}!</h2>
            <p>Te ha tocado la: <strong>{sala_asignada}</strong></p>
            <ul>
                <li><strong>Fecha:</strong> {fecha}</li>
                <li><strong>Hora:</strong> {hora.strftime('%H:%M')}</li>
                <li><strong>Estudiantes:</strong> {cantidad}</li>
            </ul>
            <a href="/" style="display: inline-block; margin-top: 10px; padding: 10px 15px; background: #27ae60; color: white; text-decoration: none; border-radius: 5px;">Hacer otra reserva</a>
        </div>
    </body>
    </html>
    """


# 5. Ruta API JSON (para cumplir con el contrato de la API)
@app.route("/api/reservas", methods=["GET", "POST"])
def api_reservas():
  if request.method == "POST":
    datos = request.get_json()
    if not datos:
      return jsonify({"error": "Datos JSON inválidos"}), 400

    try:
      fecha = datetime.strptime(datos["fecha"], "%Y-%m-%d").date()
      hora = datetime.strptime(datos["hora"], "%H:%M").time()
      cantidad = int(datos["cantidad"])
      sala_asignada = elegir_sala(cantidad)
    except (KeyError, ValueError):
      return (
          jsonify({"error": "Faltan campos o formato de fecha/hora incorrecto"}),
          400,
      )

    # Validar choque de horario en la API (Error 409)
    choque = Reserva.query.filter_by(
        fecha=fecha, hora=hora, sala=sala_asignada
    ).first()
    if choque:
      return (
          jsonify({
              "error": "Conflicto de horario",
              "mensaje": (
                  f"La {sala_asignada} ya está reservada en esa fecha y hora."
                  " Elige otra hora."
              ),
          }),
          409,
      )

    nueva = Reserva(
        nombre=datos["nombre"],
        fecha=fecha,
        hora=hora,
        cantidad=cantidad,
        sala=sala_asignada,
    )
    db.session.add(nueva)
    db.session.commit()
    return jsonify(reserva_schema.dump(nueva)), 201

  # GET: Devuelve todas las reservas en JSON
  todas = Reserva.query.all()
  return jsonify(reservas_schema.dump(todas)), 200


# 6. Ruta DELETE para eliminar reserva por ID (Error 404 o éxito 204)
@app.route("/api/reservas/<int:id>", methods=["DELETE"])
def eliminar_reserva(id):
  reserva = Reserva.query.get(id)
  if not reserva:
    return jsonify({"error": "Reserva no encontrada"}), 404

  db.session.delete(reserva)
  db.session.commit()
  return "", 204


if __name__ == "__main__":
  app.run(debug=True)
