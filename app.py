import streamlit as st
from detector import detectar_contenido_lesivo

st.title('🔍 Detector de Contenido Lesivo')
st.write('Ingresa un texto para analizar si contiene injuria o calumnia.')

texto = st.text_area('Texto a analizar:', height=150)

if st.button('Analizar'):
    if texto:
        r = detectar_contenido_lesivo(texto)
        st.subheader('Resultado:')
        if 'LESIVO' in r['clasificacion']:
            st.error(f"{r['clasificacion']}  —  Confianza: {r['confianza']}")
        else:
            st.success(f"{r['clasificacion']}  —  Confianza: {r['confianza']}")