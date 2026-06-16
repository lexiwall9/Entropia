import pandas as pd

# ==========================
# ETAPA 1: CARGA DEL DATASET
# ==========================

archivo = "d9_strong.csv"

df = pd.read_csv(archivo)

print("\n===================================")
print("ETAPA 1 - ANALISIS DEL DATASET")
print("===================================\n")

print("Primeras 10 filas:")
print(df.head(10))

print("\n-----------------------------------")
print("Dimensiones del dataset")
print("-----------------------------------")

print("Filas :", df.shape[0])
print("Columnas :", df.shape[1])

print("\n-----------------------------------")
print("Variables")
print("-----------------------------------")

print(list(df.columns))

print("\n-----------------------------------")
print("Tipos de datos")
print("-----------------------------------")

print(df.dtypes)

print("\n-----------------------------------")
print("Valores faltantes")
print("-----------------------------------")

print(df.isnull().sum())

print("\n-----------------------------------")
print("Dominio de cada variable")
print("-----------------------------------")

for columna in df.columns:
    valores = sorted(df[columna].unique())
    print(f"{columna} = {valores}")

print("\n-----------------------------------")
print("Cantidad de categorias")
print("-----------------------------------")

for columna in df.columns:
    print(f"{columna} -> {df[columna].nunique()} categorias")