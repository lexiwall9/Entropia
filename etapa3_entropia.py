import pandas as pd
import numpy as np

# =====================================
# ETAPA 3: ENTROPIA DE SHANNON
# =====================================

df = pd.read_csv("d9_strong.csv")

print("\n")
print("="*60)
print("ETAPA 3 - ENTROPIA DE SHANNON")
print("="*60)

entropias = {}

for columna in df.columns:

    print("\n")
    print("-"*60)
    print(f"VARIABLE: {columna}")
    print("-"*60)

    # Frecuencias
    frecuencias = df[columna].value_counts().sort_index()

    # Probabilidades
    probabilidades = frecuencias / len(df)

    tabla = pd.DataFrame({
        "Frecuencia": frecuencias,
        "Probabilidad": probabilidades.round(6)
    })

    print(tabla)

    # Entropía
    H = -np.sum(probabilidades * np.log2(probabilidades))

    entropias[columna] = H

    print(f"\nH({columna}) = {H:.6f} bits")

print("\n")
print("="*60)
print("RESUMEN DE ENTROPIAS")
print("="*60)

for variable, valor in entropias.items():

    print(f"{variable:>3} --> {valor:.6f} bits")