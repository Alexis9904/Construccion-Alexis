from models.db import get_conexion

def obtener_proveedores():
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT id, nombre, contacto FROM proveedores")
    datos = cursor.fetchall()
    conexion.close()
    return [{"id": r[0], "nombre": r[1], "contacto": r[2]} for r in datos]

def agregar_proveedor(nombre, contacto):
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO proveedores (nombre, contacto) VALUES (%s, %s)",
        (nombre, contacto)
    )
    conexion.commit()
    conexion.close()
