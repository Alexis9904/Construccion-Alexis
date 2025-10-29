from flask import Blueprint, jsonify, request
from models.contabilidad_model import agregar_contabilidad, obtener_contabilidad, contar_reportes

contabilidad_bp = Blueprint("contabilidad", __name__, url_prefix="/contabilidad")

@contabilidad_bp.route("/", methods=["GET"])
def get_contabilidad():
    return jsonify(obtener_contabilidad())

@contabilidad_bp.route("/", methods=["POST"])
def registrar_contabilidad():
    data = request.json
    agregar_contabilidad(
        data.get("factura"),
        data.get("recibo"),
        data.get("estado_cuenta"),
        data.get("reporte")
    )
    return jsonify({"mensaje": "Registro contable agregado correctamente"}), 201

@contabilidad_bp.route("/reportes", methods=["GET"])
def cantidad_reportes():
    return jsonify({"cantidad_reportes": contar_reportes()})

@contabilidad_bp.route("/ajustes", methods=["POST"])
def ajustes():
    return jsonify({"mensaje": "Revisión de ajustes completada"})

@contabilidad_bp.route("/alerta", methods=["POST"])
def alerta_balance():
    return jsonify({"mensaje": "¡Alerta de balance general creada!"})
