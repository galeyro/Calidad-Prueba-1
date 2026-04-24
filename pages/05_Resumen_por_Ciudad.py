from __future__ import annotations

import streamlit as st

from utils.gestor import contar_por_ciudad


st.title("Resumen de Clientes por Ciudad")

df = st.session_state.get("df")

if df is None or df.empty:
    st.warning("No hay datos cargados. Vuelva a la pagina principal para revisar la carga del CSV.")
else:
    resultado = contar_por_ciudad(df)
    ciudad_top = resultado.iloc[0]

    col1, col2 = st.columns(2)
    col1.metric("Ciudad con mas clientes", ciudad_top["ciudad"])
    col2.metric("Cantidad", int(ciudad_top["total_clientes"]))

    st.dataframe(resultado, use_container_width=True, hide_index=True)
