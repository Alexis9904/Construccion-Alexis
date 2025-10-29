from flask import Blueprint, jsonify, request
from models.ventas_model import registrar_venta_db

ventas_bp = Blueprint("ventas", __name__, url_prefix="/ventas")

@ventas_bp.route("/", methods=["POST"])
def registrar_venta():
    data = request.json
    cliente = data.get("cliente")
    repuesto = data.get("repuesto")
    precio = data.get("precio")
    cantidad = data.get("cantidad")
    comentario = data.get("comentario", "")

    if not cliente or not repuesto or not precio or not cantidad:
        return jsonify({"error": "Faltan datos para la venta"}), 400

    registrar_venta_db(cliente, repuesto, precio, cantidad, comentario)
    return jsonify({"mensaje": "Venta registrada correctamente"}), 201
