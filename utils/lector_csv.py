from __future__ import annotations

from pathlib import Path

import pandas as pd


COLUMNAS_ESPERADAS = ["id", "nombre", "email", "ciudad", "edad", "extra"]
COLUMNAS_REQUERIDAS = ["id", "nombre", "email", "ciudad", "edad"]
COLUMNAS_VISIBLES = ["id", "nombre", "email", "ciudad", "edad"]


def _normalizar_texto(valor: object) -> str:
    if pd.isna(valor):
        return ""
    return str(valor).strip()


def _normalizar_ciudad(valor: object) -> str:
    return _normalizar_texto(valor).title()


def cargar_csv(ruta: str) -> tuple[pd.DataFrame, list[str]]:
    errores: list[str] = []
    ruta_archivo = Path(ruta)

    if not ruta_archivo.exists() or not ruta_archivo.is_file():
        errores.append(
            "Error: no fue posible acceder al archivo CSV. Verifique la ruta y el nombre del archivo."
        )
        return pd.DataFrame(columns=COLUMNAS_VISIBLES), errores

    if ruta_archivo.stat().st_size == 0:
        errores.append(
            "Error: no fue posible acceder al archivo CSV. Verifique la ruta y el nombre del archivo."
        )
        return pd.DataFrame(columns=COLUMNAS_VISIBLES), errores

    try:
        df = pd.read_csv(ruta_archivo)
    except Exception:
        errores.append(
            "Error: no fue posible acceder al archivo CSV. Verifique la ruta y el nombre del archivo."
        )
        return pd.DataFrame(columns=COLUMNAS_VISIBLES), errores

    if list(df.columns) != COLUMNAS_ESPERADAS:
        errores.append(
            "Error: estructura del archivo no reconocida. Revise las columnas requeridas."
        )
        return pd.DataFrame(columns=COLUMNAS_VISIBLES), errores

    registros_validos: list[dict[str, object]] = []
    registros_invalidos = 0

    for indice, fila in df.iterrows():
        fila_limpia = {columna: _normalizar_texto(fila[columna]) for columna in COLUMNAS_ESPERADAS}
        numero_fila = indice + 2

        faltantes = [col for col in COLUMNAS_REQUERIDAS if not fila_limpia[col]]
        if faltantes:
            registros_invalidos += 1
            errores.append(
                f"Fila {numero_fila}: registro descartado por campos vacios ({', '.join(faltantes)})."
            )
            continue

        if fila_limpia["extra"]:
            registros_invalidos += 1
            errores.append(
                f"Fila {numero_fila}: registro descartado porque la columna extra contiene un valor no permitido."
            )
            continue

        try:
            fila_limpia["id"] = int(fila_limpia["id"])
            fila_limpia["edad"] = int(fila_limpia["edad"])
        except ValueError:
            registros_invalidos += 1
            errores.append(
                f"Fila {numero_fila}: registro descartado porque id o edad no son numericos."
            )
            continue

        fila_limpia["nombre"] = fila_limpia["nombre"].title()
        fila_limpia["email"] = fila_limpia["email"].lower()
        fila_limpia["ciudad"] = _normalizar_ciudad(fila_limpia["ciudad"])
        registros_validos.append(
            {columna: fila_limpia[columna] for columna in COLUMNAS_VISIBLES}
        )

    if registros_invalidos:
        errores.insert(
            0,
            f"Advertencia: se excluyeron {registros_invalidos} registros con datos no validos.",
        )

    df_valido = pd.DataFrame(registros_validos, columns=COLUMNAS_VISIBLES)
    return df_valido, errores
