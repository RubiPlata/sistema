"""Análisis de correlación: responde la pregunta del caso de estudio
'¿Qué variables influyen en los productos defectuosos?'
Correlaciona temperatura, vibración y presión de las máquinas con la
tasa de defectos de los productos que fabricaron (Unidad III: Análisis
supervisado / correlación de variables)."""
import pandas as pd
from database.connection import db


def variables_influyen_defectos():
    maquinas = list(db.maquinas.find())
    producciones = list(db.produccion.find())
    calidad = list(db.calidad.find())

    if not maquinas or not producciones or not calidad:
        return {"correlaciones": [], "detalle": [], "mensaje": "Aún no hay suficientes datos capturados."}

    # Tasa de defectos por producto (suma defectos / suma inspeccionado)
    df_calidad = pd.DataFrame(calidad)
    for c in ["cantidad_inspeccionada", "cantidad_defectos"]:
        df_calidad[c] = pd.to_numeric(df_calidad.get(c, 0), errors="coerce").fillna(0)
    tasa_por_producto = (
        df_calidad.groupby("producto_codigo")
        .apply(lambda g: g["cantidad_defectos"].sum() / g["cantidad_inspeccionada"].sum()
               if g["cantidad_inspeccionada"].sum() > 0 else 0)
    ).to_dict()

    # Variables numéricas por máquina
    df_maquinas = pd.DataFrame(maquinas)
    for c in ["temperatura", "vibracion", "presion"]:
        if c not in df_maquinas.columns:
            df_maquinas[c] = 0
        df_maquinas[c] = pd.to_numeric(df_maquinas[c], errors="coerce").fillna(0)
    variables_por_maquina = df_maquinas.set_index("codigo")[["temperatura", "vibracion", "presion"]].to_dict("index")

    # Cruce: cada registro de producción liga una máquina con un producto
    filas = []
    for p in producciones:
        maq = p.get("maquina_codigo")
        prod = p.get("producto_codigo")
        if maq in variables_por_maquina and prod in tasa_por_producto:
            v = variables_por_maquina[maq]
            filas.append({
                "temperatura": v["temperatura"],
                "vibracion": v["vibracion"],
                "presion": v["presion"],
                "tasa_defectos": tasa_por_producto[prod],
            })

    if len(filas) < 5:
        return {"correlaciones": [], "detalle": [], "mensaje": "Captura más registros de producción y calidad para calcular la correlación."}

    df = pd.DataFrame(filas)
    correlaciones_serie = df.corr(numeric_only=True)["tasa_defectos"].drop("tasa_defectos")

    etiquetas = {"temperatura": "Temperatura", "vibracion": "Vibración", "presion": "Presión"}
    resultado = []
    for variable, valor in correlaciones_serie.items():
        valor = 0 if pd.isna(valor) else round(float(valor), 3)
        magnitud = abs(valor)
        if magnitud >= 0.5:
            interpretacion = "Influencia fuerte"
        elif magnitud >= 0.25:
            interpretacion = "Influencia moderada"
        else:
            interpretacion = "Influencia baja"
        resultado.append({
            "variable": etiquetas.get(variable, variable),
            "correlacion": valor,
            "interpretacion": interpretacion,
        })
    resultado.sort(key=lambda r: abs(r["correlacion"]), reverse=True)
    return {"correlaciones": resultado, "n_registros": len(df)}


def acciones_para_reducir_paros():
    """Responde: '¿Qué acciones pueden reducir los tiempos muertos?'
    Toma las causas de paro con más minutos acumulados y sugiere una
    acción concreta para cada una."""
    paros = list(db.paros.find())
    if not paros:
        return []

    df = pd.DataFrame(paros)
    df["duracion_minutos"] = pd.to_numeric(df.get("duracion_minutos", 0), errors="coerce").fillna(0)

    resumen = (
        df.groupby("causa")
        .agg(minutos_totales=("duracion_minutos", "sum"), eventos=("duracion_minutos", "count"))
        .reset_index()
        .sort_values("minutos_totales", ascending=False)
    )

    acciones = {
        "Falla mecánica": "Reforzar el mantenimiento preventivo y revisar piezas de desgaste frecuente.",
        "Falta de materia prima": "Mejorar la planeación de compras y mantener un stock de seguridad.",
        "Cambio de turno": "Estandarizar el protocolo de entrega de turno para reducir tiempos muertos.",
        "Mantenimiento no programado": "Programar mantenimientos preventivos con base en el modelo de predicción de fallas.",
        "Falla eléctrica": "Inspeccionar periódicamente las instalaciones eléctricas de las máquinas críticas.",
        "Ajuste de calidad": "Capacitar a los operadores en configuración inicial de máquina para reducir reprocesos.",
        "Falta de operador": "Revisar la asignación de personal por turno y línea de producción.",
        "Error de programación": "Reforzar la capacitación en el software de control de las máquinas.",
    }

    resultado = []
    for _, fila in resumen.head(5).iterrows():
        resultado.append({
            "causa": fila["causa"],
            "minutos_totales": round(float(fila["minutos_totales"]), 1),
            "eventos": int(fila["eventos"]),
            "accion_recomendada": acciones.get(fila["causa"], "Analizar la causa raíz junto con el equipo de mantenimiento."),
        })
    return resultado