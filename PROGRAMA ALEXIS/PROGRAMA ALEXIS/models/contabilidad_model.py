from models.db import get_conexion

def agregar_contabilidad(factura, recibo, estado_cuenta, reporte):
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO contabilidad (factura, recibo, estado_cuenta, reporte) VALUES (%s, %s, %s, %s)",
        (factura, recibo, estado_cuenta, reporte)
    )
    conexion.commit()
    conexion.close()

def obtener_contabilidad():
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM contabilidad")
    datos = cursor.fetchall()
    conexion.close()
    return [
        {"id": r[0], "factura": r[1], "recibo": r[2], "estado_cuenta": r[3], "reporte": r[4]}
        for r in datos
    ]

def contar_reportes():
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT COUNT(*) FROM contabilidad")
    cantidad = cursor.fetchone()[0]
    conexion.close()
    return cantidad
