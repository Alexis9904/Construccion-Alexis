from flask import Blueprint, jsonify, request
from models.repuestos_model import obtener_repuestos, agregar_repuesto

repuestos_bp = Blueprint("repuestos", __name__, url_prefix="/repuestos")

@repuestos_bp.route("/", methods=["GET"])
def get_repuestos():
    return jsonify(obtener_repuestos())

@repuestos_bp.route("/", methods=["POST"])
def add_repuesto():
    data = request.json
    nombre = data.get("nombre")
    marca = data.get("marca")
    cantidad = data.get("cantidad")
    precio = data.get("precio")

    if not nombre or not cantidad or not precio:
        return jsonify({"error": "Faltan datos obligatorios"}), 400

    agregar_repuesto(nombre, marca, cantidad, precio)
    return jsonify({"mensaje": f"Repuesto {nombre} agregado correctamente"}), 201
