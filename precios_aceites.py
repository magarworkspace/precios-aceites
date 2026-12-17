import streamlit as st
import pandas as pd

st.set_page_config(page_title="Precios Aceites", page_icon="🛢️", layout="wide")

st.title("🛢️ Lista de Precios Actualizada - Aceites y Refrigerantes")
st.caption("Consulta en tiempo real. Si acabas de actualizar un precio, presiona F5.")

URL_SHEETS = "https://docs.google.com/spreadsheets/d/e/2PACX-1vQ146t8F1xd_ePC9AJiIhWo6noD4k5mSoYllqZrt6jqrhTFLFLwRjtanNnU84wPag65zRCS_GC3ZTwf/pub?gid=0&single=true&output=csv"

@st.cache_data(ttl=15)
def cargar_datos(url):
    df = pd.read_csv(url)
    df = df.replace("#VALUE!", "PENDIENTE")
    return df

try:
    df = cargar_datos(URL_SHEETS)

    busqueda = st.text_input("🔍 Buscar por Marca, Viscosidad o SKU (ej. 5W-30, MOBIL, MOT530):", "")

    if busqueda:
        filtro = df.apply(lambda fila: fila.astype(str).str.contains(busqueda, case=False).any(), axis=1)
        df_mostrar = df[filtro]
    else:
        df_mostrar = df

    st.dataframe(df_mostrar, use_container_width=True, hide_index=True, height=600)

except Exception as e:
    st.error("⚠️ No se pudo conectar con Google Sheets. Revisa tu conexión a internet.")
