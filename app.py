import streamlit as st
import streamlit.components.v1 as components

# 1. Este es el bloque de texto donde guardamos el HTML
mi_codigo_html = """
<div style="background-color: lightblue; padding: 20px; border-radius: 10px;">
    <h1 style="color: darkblue;">¡Hola! Esta es mi primera App</h1>
    <p>Este diseño está hecho con HTML, pero está siendo enviado a través de Python.</p>
</div>
"""

# 2. Aquí Streamlit coge ese texto y lo convierte en web
components.html(mi_codigo_html, height=300)
