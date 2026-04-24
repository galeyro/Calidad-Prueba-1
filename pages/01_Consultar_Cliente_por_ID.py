from __future__ import annotations

import streamlit as st

from utils.gestor import buscar_por_id


st.title("Consultar Cliente por ID")

df = st.session_state.get("df")

if df is None or df.empty:
    st.warning("No hay datos cargados. Vuelva a la pagina principal para revisar la carga del CSV.")
else:
    id_buscado = st.number_input("Ingrese el ID del cliente", min_value=1, step=1, format="%d")

    if st.button("Buscar"):
        resultado = buscar_por_id(df, int(id_buscado))
        if resultado.empty:
            st.error("Cliente no encontrado.")
        else:
            st.success(f"Se encontro {len(resultado)} cliente(s) con el ID {int(id_buscado)}.")
            st.dataframe(resultado, use_container_width=True, hide_index=True)
