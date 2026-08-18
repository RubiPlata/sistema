"""CRUD de Calidad"""
from flask import Blueprint, render_template, request, redirect, url_for
from bson.objectid import ObjectId
from database.connection import db

calidad_bp = Blueprint("calidad", __name__, url_prefix="/calidad")
coleccion = db.calidad

CAMPOS = [
    {"nombre": "fecha", "label": "Fecha", "tipo": "date", "placeholder": ""},
    {"nombre": "producto_codigo", "label": "Código Producto", "tipo": "text", "placeholder": "Ej: PRD-001"},
    {"nombre": "cantidad_inspeccionada", "label": "Cantidad Inspeccionada", "tipo": "number", "placeholder": "Ej: 200"},
    {"nombre": "cantidad_defectos", "label": "Cantidad Defectos", "tipo": "number", "placeholder": "Ej: 5"},
    {"nombre": "tipo_defecto", "label": "Tipo de Defecto", "tipo": "text", "placeholder": "Ej: Rayado"},
]


@calidad_bp.route("/")
def index():
    registros = list(coleccion.find())
    return render_template(
        "crud.html", titulo="Calidad", campos=CAMPOS, registros=registros,
        item=None, endpoint_guardar="calidad.guardar",
        endpoint_editar="calidad.editar", endpoint_eliminar="calidad.eliminar"
    )


@calidad_bp.route("/guardar", methods=["POST"])
def guardar():
    datos = {c["nombre"]: request.form.get(c["nombre"]) for c in CAMPOS}
    coleccion.insert_one(datos)
    return redirect(url_for("calidad.index"))


@calidad_bp.route("/editar/<id>", methods=["GET", "POST"])
def editar(id):
    if request.method == "POST":
        datos = {c["nombre"]: request.form.get(c["nombre"]) for c in CAMPOS}
        coleccion.update_one({"_id": ObjectId(id)}, {"$set": datos})
        return redirect(url_for("calidad.index"))
    item = coleccion.find_one({"_id": ObjectId(id)})
    registros = list(coleccion.find())
    return render_template(
        "crud.html", titulo="Editar Calidad", campos=CAMPOS, registros=registros,
        item=item, endpoint_guardar="calidad.editar",
        endpoint_editar="calidad.editar", endpoint_eliminar="calidad.eliminar"
    )


@calidad_bp.route("/eliminar/<id>")
def eliminar(id):
    coleccion.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("calidad.index"))