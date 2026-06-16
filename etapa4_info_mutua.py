import pandas as pd
import numpy as np

# =====================================
# ETAPA 4: INFORMACION MUTUA
# =====================================

df = pd.read_csv("d9_strong.csv")

print("\n")
print("="*70)
print("ETAPA 4 - INFORMACION MUTUA ENTRE VARIABLES")
print("="*70)

# -------------------------------------------------
# Funcion para calcular Informacion Mutua
# -------------------------------------------------

def informacion_mutua(x, y):
    n = len(x)

    valores_x = sorted(x.unique())
    valores_y = sorted(y.unique())

    im = 0

    for vx in valores_x:
        for vy in valores_y:

            p_xy = ((x == vx) & (y == vy)).sum() / n
            p_x = (x == vx).sum() / n
            p_y = (y == vy).sum() / n

            if p_xy > 0:
                im += p_xy * np.log2(p_xy / (p_x * p_y))

    return im


# -------------------------------------------------
# Ejemplo detallado con x1 y x2
# -------------------------------------------------

var_x = "x1"
var_y = "x2"

print("\n")
print("="*70)
print(f"EJEMPLO DETALLADO: I({var_x}; {var_y})")
print("="*70)

tabla_frecuencias = pd.crosstab(df[var_x], df[var_y])
tabla_probabilidades = tabla_frecuencias / len(df)

print("\nTabla de frecuencias conjuntas:")
print(tabla_frecuencias)

print("\nTabla de probabilidades conjuntas P(x,y):")
print(tabla_probabilidades.round(6))

print("\nProbabilidades marginales:")

px = df[var_x].value_counts(normalize=True).sort_index()
py = df[var_y].value_counts(normalize=True).sort_index()

print(f"\nP({var_x}):")
print(px.round(6))

print(f"\nP({var_y}):")
print(py.round(6))

print("\nCalculo termino por termino:")

im_total = 0

for vx in sorted(df[var_x].unique()):
    for vy in sorted(df[var_y].unique()):

        p_xy = ((df[var_x] == vx) & (df[var_y] == vy)).sum() / len(df)
        p_x = (df[var_x] == vx).sum() / len(df)
        p_y = (df[var_y] == vy).sum() / len(df)

        if p_xy > 0:
            termino = p_xy * np.log2(p_xy / (p_x * p_y))
            im_total += termino

            print(
                f"P({var_x}={vx},{var_y}={vy})={p_xy:.6f}, "
                f"P({var_x}={vx})={p_x:.6f}, "
                f"P({var_y}={vy})={p_y:.6f}, "
                f"termino={termino:.6f}"
            )

print(f"\nI({var_x};{var_y}) = {im_total:.6f} bits")


# -------------------------------------------------
# Calculo de IM entre todos los pares de variables
# -------------------------------------------------

print("\n")
print("="*70)
print("INFORMACION MUTUA ENTRE TODOS LOS PARES")
print("="*70)

variables = list(df.columns)

resultados_im = []

for i in range(len(variables)):
    for j in range(i + 1, len(variables)):

        xi = variables[i]
        xj = variables[j]

        im = informacion_mutua(df[xi], df[xj])

        resultados_im.append((xi, xj, im))

        print(f"I({xi}; {xj}) = {im:.6f} bits")


# -------------------------------------------------
# Pares con mayor informacion mutua
# -------------------------------------------------

print("\n")
print("="*70)
print("PARES ORDENADOS POR MAYOR INFORMACION MUTUA")
print("="*70)

resultados_ordenados = sorted(resultados_im, key=lambda x: x[2], reverse=True)

for xi, xj, im in resultados_ordenados:
    print(f"{xi:>3} - {xj:<3}  IM = {im:.6f} bits")