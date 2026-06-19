import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =====================================
# ETAPA 5: MATRIZ DE INFORMACION MUTUA
# =====================================

df = pd.read_csv("d9_strong.csv")

print("\n")
print("="*70)
print("ETAPA 5 - MATRIZ DE INFORMACION MUTUA")
print("="*70)

# -------------------------------------------------
# Funcion para calcular informacion mutua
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
# Construccion de la matriz IM
# -------------------------------------------------
variables = list(df.columns)
n = len(variables)

matriz_im = pd.DataFrame(
    np.zeros((n, n)),
    index=variables,
    columns=variables
)

for i in range(n):
    for j in range(n):
        if i == j:
            matriz_im.iloc[i, j] = 0
        else:
            matriz_im.iloc[i, j] = informacion_mutua(
                df[variables[i]],
                df[variables[j]]
            )

# -------------------------------------------------
# Mostrar matriz en consola
# -------------------------------------------------
print("\nMATRIZ DE INFORMACION MUTUA:")
print(matriz_im.round(6))

print("\n")
print("="*70)
print("INTERPRETACION")
print("="*70)

print("Cada celda representa la Informacion Mutua entre dos variables.")
print("Mientras mayor sea el valor, mayor dependencia existe entre ellas.")
print("La diagonal principal es 0 porque no se considera I(Xi;Xi).")
print("La matriz es simetrica porque I(Xi;Xj) = I(Xj;Xi).")

# -------------------------------------------------
# Guardar matriz en CSV
# -------------------------------------------------
matriz_im.round(6).to_csv("matriz_im.csv")

print("\nArchivo generado: matriz_im.csv")

# -------------------------------------------------
# Graficar matriz IM como imagen
# -------------------------------------------------
plt.figure(figsize=(10, 8))
plt.imshow(
    matriz_im,
    interpolation="nearest",
    cmap="Wistia"
)

plt.title("Matriz de Informacion Mutua (IM)")
plt.xticks(range(n), variables, rotation=45)
plt.yticks(range(n), variables)

plt.colorbar(label="Informacion Mutua (bits)")

# Escribir valores dentro de cada celda
for i in range(n):
    for j in range(n):
        plt.text(
            j,
            i,
            f"{matriz_im.iloc[i, j]:.3f}",
            ha="center",
            va="center"
        )

plt.tight_layout()
plt.savefig("matriz_im.png", dpi=300)
plt.show()

print("Imagen generada: matriz_im.png")