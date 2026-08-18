"""CRUD de Operadores"""
from flask import Blueprint, render_template, request, redirect, url_for
from bson.objectid import ObjectId
from database.connection import db

operadores_bp = Blueprint("operadores", __name__, url_prefix="/operadores")
coleccion = db.operadores

CAMPOS = [
    {"nombre": "nombre", "label": "Nombre", "tipo": "text", "placeholder": "Ej: Juan Pérez"},
    {"nombre": "codigo", "label": "Código", "tipo": "text", "placeholder": "Ej: OP-01"},
    {"nombre": "turno", "label": "Turno", "tipo": "text", "placeholder": "Ej: Matutino"},
    {"nombre": "area", "label": "Área", "tipo": "text", "placeholder": "Ej: Línea A"},
]


@operadores_bp.route("/")
def index():
    registros = list(coleccion.find())
    return render_template(
        "crud.html", titulo="Operadores", campos=CAMPOS, registros=registros,
        item=None, endpoint_guardar="operadores.guardar",
        endpoint_editar="operadores.editar", endpoint_eliminar="operadores.eliminar"
    )


@operadores_bp.route("/guardar", methods=["POST"])
def guardar():
    datos = {c["nombre"]: request.form.get(c["nombre"]) for c in CAMPOS}
    coleccion.insert_one(datos)
    return redirect(url_for("operadores.index"))


@operadores_bp.route("/editar/<id>", methods=["GET", "POST"])
def editar(id):
    if request.method == "POST":
        datos = {c["nombre"]: request.form.get(c["nombre"]) for c in CAMPOS}
        coleccion.update_one({"_id": ObjectId(id)}, {"$set": datos})
        return redirect(url_for("operadores.index"))
    item = coleccion.find_one({"_id": ObjectId(id)})
    registros = list(coleccion.find())
    return render_template(
        "crud.html", titulo="Editar Operador", campos=CAMPOS, registros=registros,
        item=item, endpoint_guardar="operadores.editar",
        endpoint_editar="operadores.editar", endpoint_eliminar="operadores.eliminar"
    )


@operadores_bp.route("/eliminar/<id>")
def eliminar(id):
    coleccion.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("operadores.index"))