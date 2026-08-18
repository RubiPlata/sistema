"""Agrupamiento (clustering) de máquinas con comportamiento similar
según fallas, paros y producción — responde la pregunta:
'¿Podemos identificar grupos de máquinas con comportamientos similares?'
Incluye PCA para reducir las 4 variables a 2 dimensiones (Unidad IV)."""
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from database.connection import db


def agrupar_maquinas(n_clusters=3):
    maquinas = list(db.maquinas.find())
    if not maquinas:
        return []

    mantenimientos = list(db.mantenimiento.find())
    paros = list(db.paros.find())
    producciones = list(db.produccion.find())

    df = pd.DataFrame(maquinas)
    codigos = df["codigo"] if "codigo" in df.columns else pd.Series(
        [m.get("codigo") for m in maquinas]
    )

    def contar(lista, campo):
        conteo = {}
        for doc in lista:
            c = doc.get(campo)
            if c:
                conteo[c] = conteo.get(c, 0) + 1
        return conteo

    fallas = contar(mantenimientos, "maquina_codigo")
    num_paros = contar(paros, "maquina_codigo")

    minutos_paro = {}
    for p in paros:
        c = p.get("maquina_codigo")
        if c:
            try:
                minutos_paro[c] = minutos_paro.get(c, 0) + float(p.get("duracion_minutos", 0))
            except (TypeError, ValueError):
                pass

    produccion_total = {}
    for pr in producciones:
        c = pr.get("maquina_codigo")
        if c:
            try:
                produccion_total[c] = produccion_total.get(c, 0) + float(pr.get("cantidad_producida", 0))
            except (TypeError, ValueError):
                pass

    df["num_fallas"] = codigos.map(lambda c: fallas.get(c, 0))
    df["num_paros"] = codigos.map(lambda c: num_paros.get(c, 0))
    df["minutos_paro"] = codigos.map(lambda c: minutos_paro.get(c, 0))
    df["produccion_total"] = codigos.map(lambda c: produccion_total.get(c, 0))

    features = df[["num_fallas", "num_paros", "minutos_paro", "produccion_total"]]

    n_grupos = min(n_clusters, max(1, len(df)))
    escalador = StandardScaler()
    X_esc = escalador.fit_transform(features)

    # Reducción de dimensionalidad con PCA (Unidad IV: Análisis no supervisado)
    n_componentes = min(2, X_esc.shape[1], max(1, len(df)))
    pca = PCA(n_components=n_componentes, random_state=42)
    X_pca = pca.fit_transform(X_esc)

    modelo = KMeans(n_clusters=n_grupos, random_state=42, n_init=10)
    etiquetas = modelo.fit_predict(X_esc)

    resultados = []
    for i, row in df.iterrows():
        pca_x = float(X_pca[i][0])
        pca_y = float(X_pca[i][1]) if X_pca.shape[1] > 1 else 0.0
        resultados.append({
            "maquina": row.get("nombre", "N/A"),
            "codigo": row.get("codigo", "N/A"),
            "grupo": int(etiquetas[i]),
            "num_fallas": int(row["num_fallas"]),
            "num_paros": int(row["num_paros"]),
            "minutos_paro": round(row["minutos_paro"], 1),
            "produccion_total": round(row["produccion_total"], 1),
            "pca_x": round(pca_x, 3),
            "pca_y": round(pca_y, 3),
        })
    return resultados