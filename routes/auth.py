"""Login / Logout del sistema"""
from functools import wraps
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
import os

auth_bp = Blueprint("auth", __name__)

USUARIO_VALIDO = os.getenv("ADMIN_USER", "admin")
CLAVE_VALIDA = os.getenv("ADMIN_PASSWORD", "admin123")


def login_requerido(f):
    @wraps(f)
    def envoltura(*args, **kwargs):
        if not session.get("usuario"):
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)
    return envoltura


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usuario = request.form.get("usuario")
        clave = request.form.get("clave")
        if usuario == USUARIO_VALIDO and clave == CLAVE_VALIDA:
            session["usuario"] = usuario
            return redirect(url_for("reportes.dashboard"))
        flash("Usuario o contraseña incorrectos")
    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))