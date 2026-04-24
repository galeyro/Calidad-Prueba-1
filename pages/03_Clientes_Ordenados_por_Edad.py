from __future__ import annotations

import streamlit as st

from utils.gestor import ordenar_por_edad


st.title("Clientes Ordenados por Edad")

df = st.session_state.get("df")

if df is None or df.empty:
    st.warning("No hay datos cargados. Vuelva a la pagina principal para revisar la carga del CSV.")
else:
    resultado = ordenar_por_edad(df)
    st.caption("Los resultados se muestran de menor a mayor edad.")
    st.dataframe(resultado, use_container_width=True, hide_index=True)
