"""CRUD de Productos"""
from flask import Blueprint, render_template, request, redirect, url_for
from bson.objectid import ObjectId
from database.connection import db

productos_bp = Blueprint("productos", __name__, url_prefix="/productos")
coleccion = db.productos

CAMPOS = [
    {"nombre": "nombre", "label": "Nombre", "tipo": "text", "placeholder": "Ej: Engrane recto"},
    {"nombre": "codigo", "label": "Código", "tipo": "text", "placeholder": "Ej: PRD-001"},
    {"nombre": "categoria", "label": "Categoría", "tipo": "text", "placeholder": "Ej: Metal"},
    {"nombre": "precio", "label": "Precio", "tipo": "number", "placeholder": "Ej: 45.50"},
    {"nombre": "stock", "label": "Stock", "tipo": "number", "placeholder": "Ej: 320"},
]



@productos_bp.route("/")
def index():
    registros = list(coleccion.find())
    return render_template(
        "crud.html", titulo="Productos", campos=CAMPOS, registros=registros,
        item=None, endpoint_guardar="productos.guardar",
        endpoint_editar="productos.editar", endpoint_eliminar="productos.eliminar"
    )


@productos_bp.route("/guardar", methods=["POST"])
def guardar():
    datos = {c["nombre"]: request.form.get(c["nombre"]) for c in CAMPOS}
    coleccion.insert_one(datos)
    return redirect(url_for("productos.index"))


@productos_bp.route("/editar/<id>", methods=["GET", "POST"])
def editar(id):
    if request.method == "POST":
        datos = {c["nombre"]: request.form.get(c["nombre"]) for c in CAMPOS}
        coleccion.update_one({"_id": ObjectId(id)}, {"$set": datos})
        return redirect(url_for("productos.index"))
    item = coleccion.find_one({"_id": ObjectId(id)})
    registros = list(coleccion.find())
    return render_template(
        "crud.html", titulo="Editar Producto", campos=CAMPOS, registros=registros,
        item=item, endpoint_guardar="productos.editar",
        endpoint_editar="productos.editar", endpoint_eliminar="productos.eliminar"
    )


@productos_bp.route("/eliminar/<id>")
def eliminar(id):
    coleccion.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("productos.index"))