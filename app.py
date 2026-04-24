from __future__ import annotations

from pathlib import Path

import streamlit as st

from utils.lector_csv import cargar_csv


RUTA_CSV_POR_DEFECTO = "data/clientes.csv"


def cargar_datos_en_sesion(ruta_csv: str) -> None:
    df, errores = cargar_csv(ruta_csv)
    st.session_state["df"] = df
    st.session_state["errores_carga"] = errores
    st.session_state["csv_path"] = ruta_csv


st.set_page_config(page_title="Gestion de Clientes", page_icon=":bar_chart:", layout="wide")

if "csv_path" not in st.session_state:
    st.session_state["csv_path"] = RUTA_CSV_POR_DEFECTO

if "df" not in st.session_state or "errores_carga" not in st.session_state:
    cargar_datos_en_sesion(st.session_state["csv_path"])

st.title("Sistema de Gestion de Clientes")
st.write(
    "Esta aplicacion carga el archivo CSV una sola vez y reutiliza los datos entre paginas para buscar, filtrar, ordenar y contar clientes."
)
st.caption("Columnas mostradas en pantalla: id, nombre, email, ciudad y edad.")

with st.sidebar:
    st.header("Carga del archivo")
    nueva_ruta = st.text_input(
        "Ruta del CSV",
        value=st.session_state["csv_path"],
        help="Si cambia la ruta o el nombre del archivo, puede recargarlo desde aqui.",
    )
    if st.button("Recargar archivo", use_container_width=True):
        cargar_datos_en_sesion(nueva_ruta)
        st.success("Carga actualizada.")

df = st.session_state["df"]
errores = st.session_state["errores_carga"]
total_omitidos = sum(1 for error in errores if error.startswith("Fila "))

col1, col2, col3 = st.columns(3)
col1.metric("Registros validos", len(df))
col2.metric("Registros omitidos", total_omitidos)
col3.metric("Ruta activa", Path(st.session_state["csv_path"]).name)

if errores:
    mensajes_error = [
        error
        for error in errores
        if error.startswith("Error:")
    ]
    advertencias = [
        error
        for error in errores
        if not error.startswith("Error:")
    ]

    if mensajes_error:
        for mensaje in mensajes_error:
            st.error(mensaje)
        st.info("Puede corregir la ruta o el nombre del archivo desde la barra lateral y volver a cargar.")

    if advertencias:
        st.warning(advertencias[0])
        if len(advertencias) > 1:
            with st.expander("Detalle de registros descartados"):
                for detalle in advertencias[1:]:
                    st.write(f"- {detalle}")

if df.empty:
    st.info("No hay datos validos cargados todavia.")
else:
    st.subheader("Vista previa de clientes validos")
    st.dataframe(df.head(20), use_container_width=True, hide_index=True)
