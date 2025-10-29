from flask import Blueprint, jsonify, request
from models.proveedores_model import obtener_proveedores, agregar_proveedor

proveedores_bp = Blueprint("proveedores", __name__, url_prefix="/proveedores")

@proveedores_bp.route("/", methods=["GET"])
def get_proveedores():
    return jsonify(obtener_proveedores())

@proveedores_bp.route("/", methods=["POST"])
def add_proveedor():
    data = request.json
    nombre = data.get("nombre")
    contacto = data.get("contacto")

    if not nombre:
        return jsonify({"error": "El nombre del proveedor es obligatorio"}), 400

    agregar_proveedor(nombre, contacto)
    return jsonify({"mensaje": f"Proveedor {nombre} agregado correctamente"}), 201
