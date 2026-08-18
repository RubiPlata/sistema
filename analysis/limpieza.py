import pandas as pd

def limpiar_dataframe(df: pd.DataFrame, columnas_numericas: list) -> pd.DataFrame:
    """Técnica básica de limpieza: quita duplicados, rellena nulos numéricos con la media
    y elimina filas sin datos clave (parte del proceso ETL de la Unidad II)."""
    df = df.drop_duplicates()
    for col in columnas_numericas:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
            df[col] = df[col].fillna(df[col].mean())
    df = df.dropna(how="all")
    return df