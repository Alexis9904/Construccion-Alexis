from models.db import get_conexion

def obtener_repuestos():
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT id, nombre, marca, cantidad, precio FROM repuestos")
    datos = cursor.fetchall()
    conexion.close()
    return [
        {"id": r[0], "nombre": r[1], "marca": r[2], "cantidad": r[3], "precio": float(r[4])}
        for r in datos
    ]

def agregar_repuesto(nombre, marca, cantidad, precio):
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO repuestos (nombre, marca, cantidad, precio) VALUES (%s, %s, %s, %s)",
        (nombre, marca, cantidad, precio)
    )
    conexion.commit()
    conexion.close()
