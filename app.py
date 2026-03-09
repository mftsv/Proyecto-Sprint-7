import pandas as pd
import streamlit as st
import plotly.express as px

# lectura de datos de archivo CSV
car_data = pd.read_csv("vehicles_us.csv")

# Configuración de página a ancho completo
st.set_page_config(
    page_title="Visualización interactiva datos de Anuncios de Coches", layout="wide")

# titulo de apliación
st.title("Visualización interactiva datos de Anuncios de Coches")

# opciones de parametros para graficos
data_columms = car_data.columns

# seleccion de parametros para graficos desde una barra lateral
with st.sidebar:
    st.header("SELECCIONA TIPO DE GRÁFICO")
    show_hist = st.checkbox('Histograma')
    show_scatter = st.checkbox('Gráfico de dispersión')

    st.header("SELECCIONA VARIABLES")
    st.header("Histograma")
    variables_hist = st. selectbox(
        "Selecciona variable a visualizar en histograma", options=data_columms)

    st.header("Gráfico de dispersión")
    variable_scatter_x = st. selectbox(
        "Selecciona variable eje X", options=data_columms)
    variable_scatter_y = st. selectbox(
        "Selecciona variable eje Y", options=data_columms)

# columnas de la app
col1, col2 = st.columns(2)

with col1:
    # boton en la apliación
    # hist_button = st.button('Construir histograma')

    # ejecución de botón
    # if hist_button:
    # texto que se muestra tras la ejecución del botón
    # st.write('Creación de un histograma para el conjunto de datos seleccionados')
    # histograma para la variable seleccionada
    # fig = px.histogram(car_data, x=variables_hist)
    # st.plotly_chart(fig)

    if show_hist:
        st.header('Histograma', divider='gray')
        st.write('Creación de un histograma para el conjunto de datos seleccionados')
        # histograma para la variable seleccionada
        fig = px.histogram(car_data, x=variables_hist)
        st.plotly_chart(fig)


with col2:
    # boton en la apliación
    # scatter_button = st.button('Construir grafico de dispersión')

    # ejecución de botón
    # if scatter_button:
    # st.write('Creación de un grafico de dispersión para el conjunto de datos seleccionados')
    # fig2 = px.scatter(car_data, x=variable_scatter_x,y=variable_scatter_y, render_mode="svg")
    # st.plotly_chart(fig2)

    if show_scatter:
        st.header('Gráfico de dispersión', divider='gray')
        st.write(
            'Creación de un grafico de dispersión para el conjunto de datos seleccionados')
        # grafico de dispersion para la variable seleccionada
        fig2 = px.scatter(car_data, x=variable_scatter_x,
                          y=variable_scatter_y, render_mode="svg")
        st.plotly_chart(fig2)
