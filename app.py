"""Punto de entrada del sistema: conecta todos los módulos y levanta el servidor."""

from flask import Flask, redirect, url_for, session
from config import Config

from routes.auth import auth_bp, login_requerido
from routes.productos import productos_bp
from routes.materia_prima import materia_prima_bp
from routes.maquinas import maquinas_bp
from routes.operadores import operadores_bp
from routes.produccion import produccion_bp
from routes.calidad import calidad_bp
from routes.mantenimiento import mantenimiento_bp
from routes.paros import paros_bp
from routes.reportes import reportes_bp

app = Flask(__name__)
app.config.from_object(Config)

app.register_blueprint(auth_bp)
app.register_blueprint(productos_bp)
app.register_blueprint(materia_prima_bp)
app.register_blueprint(maquinas_bp)
app.register_blueprint(operadores_bp)
app.register_blueprint(produccion_bp)
app.register_blueprint(calidad_bp)
app.register_blueprint(mantenimiento_bp)
app.register_blueprint(paros_bp)
app.register_blueprint(reportes_bp)


@app.before_request
def requerir_sesion():
    from flask import request
    rutas_libres = ("auth.login", "static")
    if request.endpoint and (request.endpoint in rutas_libres or request.endpoint.startswith("static")):
        return
    if not session.get("usuario"):
        return redirect(url_for("auth.login"))


@app.route("/")
def inicio():
    return redirect(url_for("reportes.dashboard"))


if __name__ == "__main__":
    app.run(debug=app.config.get("DEBUG", True))