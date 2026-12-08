# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 16:36:09 2026

@author: juan_munoz
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df_ventas = pd.read_csv(r"C:\Users\juan_munoz\OneDrive - CORPORATIVO FRAGUA\Escritorio\ejemplo\products-100.csv")
df_ventas.info()

valor = int(input("inserta el valor:"))
def costo_producto(row):
        return valor * row["price"]

df_ventas["venta"] = df_ventas.apply(costo_producto, axis=1)

df_venta_ordenado = df_ventas.sort_values(by="venta", ascending=False).head(20)
plt.figure(figsize=(15,8))

plt.bar(df_venta_ordenado["name"], df_venta_ordenado["venta"], color="skyblue", edgecolor="black")
plt.xlabel("categoria")
plt.ylabel("venta")
plt.title("venta por producto")
plt.xticks(rotation=45)
plt.show()


resultado_nombre = input("ingresa producto buscado: ")

resultado = df_ventas[df_ventas["name"].str.lower()== resultado_nombre.lower()]

if not resultado.empty:
    precio = resultado["price"].values[0]
    stock = resultado["stock"].values[0]
    print(f"el producto buscado cuesta: ${precio} y hay en stock: {stock}")
else:
    print("no se econtro el producto")
    
    
