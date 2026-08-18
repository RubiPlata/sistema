"""CRUD de Paros de producción"""
from flask import Blueprint, render_template, request, redirect, url_for
from bson.objectid import ObjectId
from database.connection import db

paros_bp = Blueprint("paros", __name__, url_prefix="/paros")
coleccion = db.paros

CAMPOS = [
    {"nombre": "fecha", "label": "Fecha", "tipo": "date", "placeholder": ""},
    {"nombre": "maquina_codigo", "label": "Código Máquina", "tipo": "text", "placeholder": "Ej: MAQ-01"},
    {"nombre": "linea_produccion", "label": "Línea de Producción", "tipo": "text", "placeholder": "Ej: Línea A"},
    {"nombre": "duracion_minutos", "label": "Duración (min)", "tipo": "number", "placeholder": "Ej: 30"},
    {"nombre": "causa", "label": "Causa", "tipo": "text", "placeholder": "Ej: Falla mecánica"},
]


@paros_bp.route("/")
def index():
    registros = list(coleccion.find())
    return render_template(
        "crud.html", titulo="Paros", campos=CAMPOS, registros=registros,
        item=None, endpoint_guardar="paros.guardar",
        endpoint_editar="paros.editar", endpoint_eliminar="paros.eliminar"
    )


@paros_bp.route("/guardar", methods=["POST"])
def guardar():
    datos = {c["nombre"]: request.form.get(c["nombre"]) for c in CAMPOS}
    coleccion.insert_one(datos)
    return redirect(url_for("paros.index"))


@paros_bp.route("/editar/<id>", methods=["GET", "POST"])
def editar(id):
    if request.method == "POST":
        datos = {c["nombre"]: request.form.get(c["nombre"]) for c in CAMPOS}
        coleccion.update_one({"_id": ObjectId(id)}, {"$set": datos})
        return redirect(url_for("paros.index"))
    item = coleccion.find_one({"_id": ObjectId(id)})
    registros = list(coleccion.find())
    return render_template(
        "crud.html", titulo="Editar Paro", campos=CAMPOS, registros=registros,
        item=item, endpoint_guardar="paros.editar",
        endpoint_editar="paros.editar", endpoint_eliminar="paros.eliminar"
    )


@paros_bp.route("/eliminar/<id>")
def eliminar(id):
    coleccion.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("paros.index"))