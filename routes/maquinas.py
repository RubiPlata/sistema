"""CRUD de Máquinas"""
from flask import Blueprint, render_template, request, redirect, url_for
from bson.objectid import ObjectId
from database.connection import db

maquinas_bp = Blueprint("maquinas", __name__, url_prefix="/maquinas")
coleccion = db.maquinas

CAMPOS = [
    {"nombre": "nombre", "label": "Nombre", "tipo": "text", "placeholder": "Ej: Torno CNC 1"},
    {"nombre": "codigo", "label": "Código", "tipo": "text", "placeholder": "Ej: MAQ-01"},
    {"nombre": "linea_produccion", "label": "Línea de Producción", "tipo": "text", "placeholder": "Ej: Línea A"},
    {"nombre": "estado", "label": "Estado", "tipo": "text", "placeholder": "Ej: Operando"},
    {"nombre": "temperatura", "label": "Temperatura", "tipo": "number", "placeholder": "Ej: 68"},
    {"nombre": "vibracion", "label": "Vibración", "tipo": "number", "placeholder": "Ej: 2.1"},
    {"nombre": "presion", "label": "Presión", "tipo": "number", "placeholder": "Ej: 4.5"},
]


@maquinas_bp.route("/")
def index():
    registros = list(coleccion.find())
    return render_template(
        "crud.html", titulo="Máquinas", campos=CAMPOS, registros=registros,
        item=None, endpoint_guardar="maquinas.guardar",
        endpoint_editar="maquinas.editar", endpoint_eliminar="maquinas.eliminar"
    )


@maquinas_bp.route("/guardar", methods=["POST"])
def guardar():
    datos = {c["nombre"]: request.form.get(c["nombre"]) for c in CAMPOS}
    coleccion.insert_one(datos)
    return redirect(url_for("maquinas.index"))


@maquinas_bp.route("/editar/<id>", methods=["GET", "POST"])
def editar(id):
    if request.method == "POST":
        datos = {c["nombre"]: request.form.get(c["nombre"]) for c in CAMPOS}
        coleccion.update_one({"_id": ObjectId(id)}, {"$set": datos})
        return redirect(url_for("maquinas.index"))
    item = coleccion.find_one({"_id": ObjectId(id)})
    registros = list(coleccion.find())
    return render_template(
        "crud.html", titulo="Editar Máquina", campos=CAMPOS, registros=registros,
        item=item, endpoint_guardar="maquinas.editar",
        endpoint_editar="maquinas.editar", endpoint_eliminar="maquinas.eliminar"
    )


@maquinas_bp.route("/eliminar/<id>")
def eliminar(id):
    coleccion.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("maquinas.index"))