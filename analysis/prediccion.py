"""Mantenimiento predictivo: estima el riesgo de falla de cada máquina
según temperatura, vibración y presión, entrenando con el historial
de mantenimientos correctivos (Objetivo general del proyecto)."""
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from database.connection import db
from sklearn.metrics import mean_squared_error, mean_absolute_error

def predecir_fallas():
    maquinas = list(db.maquinas.find())
    mantenimientos = list(db.mantenimiento.find())

    if not maquinas:
        return []

    df = pd.DataFrame(maquinas)
    for campo in ["temperatura", "vibracion", "presion"]:
        if campo not in df.columns:
            df[campo] = 0
        df[campo] = pd.to_numeric(df[campo], errors="coerce").fillna(0)

    fallas_por_maquina = {}
    for m in mantenimientos:
        codigo = m.get("maquina_codigo")
        tipo = str(m.get("tipo", "")).lower()
        if codigo:
            fallas_por_maquina[codigo] = fallas_por_maquina.get(codigo, 0) + (
                1 if "correctivo" in tipo else 0
            )

    df["fallas_previas"] = df["codigo"].map(lambda c: fallas_por_maquina.get(c, 0))
    df["riesgo_label"] = (df["fallas_previas"] > 0).astype(int)

    X = df[["temperatura", "vibracion", "presion"]]
    y = df["riesgo_label"]

    if y.nunique() >= 2 and len(df) >= 4:
        modelo = RandomForestClassifier(n_estimators=100, random_state=42)
        modelo.fit(X, y)
        y_pred = modelo.predict(X)
        mse = mean_squared_error(y, y_pred)
        mae = mean_absolute_error(y, y_pred)
        probabilidades = modelo.predict_proba(X)[:, 1]
    else:
        maximo = X.max().replace(0, 1)
        probabilidades = (X / maximo).mean(axis=1).values

    resultados = []
    for i, row in df.iterrows():
        prob = float(probabilidades[i])
        if prob >= 0.7:
            recomendacion = "Riesgo alto: programar mantenimiento preventivo pronto"
        elif prob >= 0.4:
            recomendacion = "Riesgo medio: monitorear la máquina"
        else:
            recomendacion = "Riesgo bajo: operación normal"
        resultados.append({
            "maquina": row.get("nombre", row.get("codigo", "N/A")),
            "codigo": row.get("codigo", "N/A"),
            "riesgo": round(prob, 2),
            "recomendacion": recomendacion,
        })

    resultados.sort(key=lambda r: r["riesgo"], reverse=True)
    return resultados