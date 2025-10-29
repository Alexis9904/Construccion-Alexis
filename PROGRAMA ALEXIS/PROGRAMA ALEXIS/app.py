from flask import Flask, send_from_directory
from flask_cors import CORS
from controllers.repuestos_controller import repuestos_bp
from controllers.ventas_controller import ventas_bp
from controllers.proveedores_controller import proveedores_bp
from controllers.contabilidad_controller import contabilidad_bp

app = Flask(__name__)
CORS(app)

# ========== Registro de controladores (Blueprints) ==========
app.register_blueprint(repuestos_bp)
app.register_blueprint(ventas_bp)
app.register_blueprint(proveedores_bp)
app.register_blueprint(contabilidad_bp)

# ========== Rutas principales / vistas ==========
@app.route("/")
def serve_index():
    return send_from_directory("views", "index.html")

@app.route("/<path:filename>")
def serve_static(filename):
    return send_from_directory("views", filename)

if __name__ == "__main__":
    app.run(debug=True)
