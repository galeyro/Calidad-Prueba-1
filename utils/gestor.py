from __future__ import annotations

import pandas as pd


def _normalizar_ciudad(ciudad: str) -> str:
    return ciudad.strip().title()


def buscar_por_id(df: pd.DataFrame, id_buscado: int) -> pd.DataFrame:
    return df[df["id"] == int(id_buscado)].copy()


def filtrar_por_ciudad(df: pd.DataFrame, ciudad: str) -> pd.DataFrame:
    ciudad_normalizada = _normalizar_ciudad(ciudad)
    return df[df["ciudad"] == ciudad_normalizada].copy()


def ordenar_por_edad(df: pd.DataFrame) -> pd.DataFrame:
    return df.sort_values(by=["edad", "nombre"], ascending=[True, True]).reset_index(drop=True)


def ordenar_por_nombre(df: pd.DataFrame) -> pd.DataFrame:
    return df.sort_values(by=["nombre", "edad"], ascending=[True, True]).reset_index(drop=True)


def contar_por_ciudad(df: pd.DataFrame) -> pd.DataFrame:
    conteo = (
        df.groupby("ciudad", as_index=False)
        .size()
        .rename(columns={"size": "total_clientes"})
        .sort_values(by=["total_clientes", "ciudad"], ascending=[False, True])
        .reset_index(drop=True)
    )
    return conteo
