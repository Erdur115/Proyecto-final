import sqlite3

# 1. Conectar a la base de datos que creó Flask
conexion = sqlite3.connect("instance/reservas.db")

# 2. Guardar toda la estructura y los datos en un archivo .sql
with open("respaldo_reservas.sql", "w", encoding="utf-8") as archivo_sql:
  for linea in conexion.iterdump():
    archivo_sql.write(f"{linea}\n")

conexion.close()
print("¡Listo! Se creó el archivo respaldo_reservas.sql")
