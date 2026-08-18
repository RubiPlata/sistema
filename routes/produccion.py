"""CRUD de Producción"""
from flask import Blueprint, render_template, request, redirect, url_for
from bson.objectid import ObjectId
from database.connection import db

produccion_bp = Blueprint("produccion", __name__, url_prefix="/produccion")
coleccion = db.produccion

CAMPOS = [
    {"nombre": "fecha", "label": "Fecha", "tipo": "date", "placeholder": ""},
    {"nombre": "linea_produccion", "label": "Línea de Producción", "tipo": "text", "placeholder": "Ej: Línea A"},
    {"nombre": "maquina_codigo", "label": "Código Máquina", "tipo": "text", "placeholder": "Ej: MAQ-01"},
    {"nombre": "producto_codigo", "label": "Código Producto", "tipo": "text", "placeholder": "Ej: PRD-001"},
    {"nombre": "operador_codigo", "label": "Código Operador", "tipo": "text", "placeholder": "Ej: OP-01"},
    {"nombre": "cantidad_producida", "label": "Cantidad Producida", "tipo": "number", "placeholder": "Ej: 250"},
    {"nombre": "tiempo_produccion_min", "label": "Tiempo (min)", "tipo": "number", "placeholder": "Ej: 120"},
]


@produccion_bp.route("/")
def index():
    registros = list(coleccion.find())
    return render_template(
        "crud.html", titulo="Producción", campos=CAMPOS, registros=registros,
        item=None, endpoint_guardar="produccion.guardar",
        endpoint_editar="produccion.editar", endpoint_eliminar="produccion.eliminar"
    )


@produccion_bp.route("/guardar", methods=["POST"])
def guardar():
    datos = {c["nombre"]: request.form.get(c["nombre"]) for c in CAMPOS}
    coleccion.insert_one(datos)
    return redirect(url_for("produccion.index"))


@produccion_bp.route("/editar/<id>", methods=["GET", "POST"])
def editar(id):
    if request.method == "POST":
        datos = {c["nombre"]: request.form.get(c["nombre"]) for c in CAMPOS}
        coleccion.update_one({"_id": ObjectId(id)}, {"$set": datos})
        return redirect(url_for("produccion.index"))
    item = coleccion.find_one({"_id": ObjectId(id)})
    registros = list(coleccion.find())
    return render_template(
        "crud.html", titulo="Editar Producción", campos=CAMPOS, registros=registros,
        item=item, endpoint_guardar="produccion.editar",
        endpoint_editar="produccion.editar", endpoint_eliminar="produccion.eliminar"
    )


@produccion_bp.route("/eliminar/<id>")
def eliminar(id):
    coleccion.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("produccion.index"))