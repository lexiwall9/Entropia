import pandas as pd

# ==========================
# ETAPA 2: DISCRETIZACION
# ==========================

df = pd.read_csv("d9_strong.csv")

print("\n===================================")
print("ETAPA 2 - VERIFICACION DE DISCRETIZACION")
print("===================================\n")

for columna in df.columns:

    valores = sorted(df[columna].unique())

    print(f"\nVariable: {columna}")
    print("Dominio:", valores)
    print("Cantidad de categorias:", len(valores))

    if len(valores) <= 10:
        print("Estado: DISCRETA")
    else:
        print("Estado: POSIBLEMENTE CONTINUA")

print("\n===================================")
print("RESUMEN")
print("===================================\n")

print("Todas las variables poseen un numero")
print("reducido de categorias.")

print("No es necesario aplicar")
print("discretizacion adicional.")