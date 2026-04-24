from __future__ import annotations

import streamlit as st

from utils.gestor import filtrar_por_ciudad


st.title("Consultar Clientes por Ciudad")

df = st.session_state.get("df")

if df is None or df.empty:
    st.warning("No hay datos cargados. Vuelva a la pagina principal para revisar la carga del CSV.")
else:
    ciudad = st.text_input("Ingrese una ciudad", placeholder="Ejemplo: Quito")

    if st.button("Filtrar"):
        resultado = filtrar_por_ciudad(df, ciudad)
        if resultado.empty:
            st.error("No existen clientes en la ciudad ingresada.")
        else:
            st.success(f"Se encontraron {len(resultado)} cliente(s) en {ciudad.strip().title()}.")
            st.dataframe(resultado, use_container_width=True, hide_index=True)
