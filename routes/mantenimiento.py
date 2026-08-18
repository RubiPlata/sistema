"""CRUD de Mantenimiento"""
from flask import Blueprint, render_template, request, redirect, url_for
from bson.objectid import ObjectId
from database.connection import db

mantenimiento_bp = Blueprint("mantenimiento", __name__, url_prefix="/mantenimiento")
coleccion = db.mantenimiento

CAMPOS = [
    {"nombre": "fecha", "label": "Fecha", "tipo": "date", "placeholder": ""},
    {"nombre": "maquina_codigo", "label": "Código Máquina", "tipo": "text", "placeholder": "Ej: MAQ-01"},
    {"nombre": "tipo", "label": "Tipo (preventivo/correctivo)", "tipo": "text", "placeholder": "Ej: Preventivo"},
    {"nombre": "descripcion", "label": "Descripción", "tipo": "text", "placeholder": "Ej: Revisión programada"},
    {"nombre": "costo", "label": "Costo", "tipo": "number", "placeholder": "Ej: 850.00"},
    {"nombre": "tecnico", "label": "Técnico", "tipo": "text", "placeholder": "Ej: Luis Hernández"},
]


@mantenimiento_bp.route("/")
def index():
    registros = list(coleccion.find())
    return render_template(
        "crud.html", titulo="Mantenimiento", campos=CAMPOS, registros=registros,
        item=None, endpoint_guardar="mantenimiento.guardar",
        endpoint_editar="mantenimiento.editar", endpoint_eliminar="mantenimiento.eliminar"
    )


@mantenimiento_bp.route("/guardar", methods=["POST"])
def guardar():
    datos = {c["nombre"]: request.form.get(c["nombre"]) for c in CAMPOS}
    coleccion.insert_one(datos)
    return redirect(url_for("mantenimiento.index"))


@mantenimiento_bp.route("/editar/<id>", methods=["GET", "POST"])
def editar(id):
    if request.method == "POST":
        datos = {c["nombre"]: request.form.get(c["nombre"]) for c in CAMPOS}
        coleccion.update_one({"_id": ObjectId(id)}, {"$set": datos})
        return redirect(url_for("mantenimiento.index"))
    item = coleccion.find_one({"_id": ObjectId(id)})
    registros = list(coleccion.find())
    return render_template(
        "crud.html", titulo="Editar Mantenimiento", campos=CAMPOS, registros=registros,
        item=item, endpoint_guardar="mantenimiento.editar",
        endpoint_editar="mantenimiento.editar", endpoint_eliminar="mantenimiento.eliminar"
    )


@mantenimiento_bp.route("/eliminar/<id>")
def eliminar(id):
    coleccion.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("mantenimiento.index"))