# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 16:36:09 2026

@author: juan_munoz
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import io

# 1. Configuración de la página (opcional pero recomendado)
st.title("Simulacion de Ventas")

# 2. Cargar datos (Nota: La función DEBE tener un return)
@st.cache_data
def procesar_datos():
    # Asegúrate de que la ruta sea correcta
    df_ventas = pd.read_csv("products-100.csv")
    return df_ventas

# Ejecutamos la función y guardamos el resultado
df_ventas = procesar_datos()
#st.write("Vista previa de los datos:")
#st.dataframe(df_ventas.head()) # Muestra la tabla en la web

# 3. Pedir el valor con st.number_input (en lugar de input())
valor = st.number_input("Inserta el valor por el que quieres multiplicar:", value=1.0)

# 4. Calcular la columna (Solo si el valor es mayor a 0)
if valor > 0:
    df_ventas["venta"] = df_ventas["price"] * valor
    df_venta_ordenado = df_ventas.sort_values(by="venta", ascending=False).head(10)
    st.write("Vista previa de los datos (con la columna de venta):")
    st.dataframe(df_ventas)
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        df_ventas.to_excel(writer, index=False, sheet_name='Ventas')
    
    # Crear el botón de descarga para Excel
    st.download_button(
        label="Descargar datos en Excel",
        data=buffer.getvalue(),
        file_name='ventas_calculadas.xlsx',
        mime='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
    )
    
    # CREAR EL GRÁFICO CON PLOTLY (Una sola línea)
    fig = px.bar(
        df_venta_ordenado, 
        x="name", 
        y="venta", 
        title="Ventas por producto (Top 20)",
        labels={"name": "Producto", "venta": "Venta"}
    )
    
    # Mostrar en Streamlit
    st.plotly_chart(fig, use_container_width=True)

# 6. Buscador de productos (con st.text_input en lugar de input())
st.subheader("Buscador de productos")
resultado_nombre = st.text_input("Ingresa el producto buscado:")

if resultado_nombre:
    # Filtrar el DataFrame
    resultado = df_ventas[df_ventas["name"].str.lower() == resultado_nombre.lower()]
    
    if not resultado.empty:
        precio = resultado["price"].values[0]
        stock = resultado["stock"].values[0]
        st.success(f"El producto **{resultado_nombre}** cuesta: **${precio}** y hay en stock: **{stock}**")
    else:
        st.error("No se encontró el producto.")
        
