from models.db import get_conexion

def registrar_venta_db(cliente, repuesto, precio, cantidad, comentario):
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO ventas (cliente, repuesto, precio, cantidad, comentario) VALUES (%s, %s, %s, %s, %s)",
        (cliente, repuesto, precio, cantidad, comentario)
    )
    conexion.commit()
    conexion.close()
