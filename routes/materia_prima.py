"""CRUD de Materia Prima"""
from flask import Blueprint, render_template, request, redirect, url_for
from bson.objectid import ObjectId
from database.connection import db

materia_prima_bp = Blueprint("materia_prima", __name__, url_prefix="/materia-prima")
coleccion = db.materia_prima

CAMPOS = [
    {"nombre": "nombre", "label": "Nombre", "tipo": "text", "placeholder": "Ej: Acero laminado"},
    {"nombre": "codigo", "label": "Código", "tipo": "text", "placeholder": "Ej: MP-001"},
    {"nombre": "cantidad", "label": "Cantidad", "tipo": "number", "placeholder": "Ej: 5000"},
    {"nombre": "unidad", "label": "Unidad", "tipo": "text", "placeholder": "Ej: kg"},
    {"nombre": "proveedor", "label": "Proveedor", "tipo": "text", "placeholder": "Ej: Aceros del Norte"},
]


@materia_prima_bp.route("/")
def index():
    registros = list(coleccion.find())
    return render_template(
        "crud.html", titulo="Materia Prima", campos=CAMPOS, registros=registros,
        item=None, endpoint_guardar="materia_prima.guardar",
        endpoint_editar="materia_prima.editar", endpoint_eliminar="materia_prima.eliminar"
    )


@materia_prima_bp.route("/guardar", methods=["POST"])
def guardar():
    datos = {c["nombre"]: request.form.get(c["nombre"]) for c in CAMPOS}
    coleccion.insert_one(datos)
    return redirect(url_for("materia_prima.index"))


@materia_prima_bp.route("/editar/<id>", methods=["GET", "POST"])
def editar(id):
    if request.method == "POST":
        datos = {c["nombre"]: request.form.get(c["nombre"]) for c in CAMPOS}
        coleccion.update_one({"_id": ObjectId(id)}, {"$set": datos})
        return redirect(url_for("materia_prima.index"))
    item = coleccion.find_one({"_id": ObjectId(id)})
    registros = list(coleccion.find())
    return render_template(
        "crud.html", titulo="Editar Materia Prima", campos=CAMPOS, registros=registros,
        item=item, endpoint_guardar="materia_prima.editar",
        endpoint_editar="materia_prima.editar", endpoint_eliminar="materia_prima.eliminar"
    )


@materia_prima_bp.route("/eliminar/<id>")
def eliminar(id):
    coleccion.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("materia_prima.index"))