import streamlit as st

st.title("Hola mundo")
st.write("esta es mi primera app web creada con streamlit")

st.subheader("que hace esta app?")
st.write(
    """
    - muestra un titulo en la parte superior
    - muestra un texto de bienvenida
    - corre una pagina web en el navegador
    """
)

st.success("felicidades ya tienes tu primera app web con streamlit.")
