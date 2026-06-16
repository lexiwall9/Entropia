import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx

# =====================================
# ETAPA 6: GRAFO PONDERADO
# =====================================

df = pd.read_csv("d9_strong.csv")

print("\n")
print("="*70)
print("ETAPA 6 - CONSTRUCCION DEL GRAFO PONDERADO")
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
# Construir matriz IM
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

print("\nMatriz de Informacion Mutua:")
print(matriz_im.round(6))


# -------------------------------------------------
# Construccion del grafo ponderado
# -------------------------------------------------
G = nx.Graph()

# Agregar nodos
for variable in variables:
    G.add_node(variable)

# Agregar aristas con peso IM
for i in range(n):
    for j in range(i + 1, n):
        peso = matriz_im.iloc[i, j]
        G.add_edge(
            variables[i],
            variables[j],
            weight=peso
        )

print("\n")
print("="*70)
print("NODOS DEL GRAFO")
print("="*70)

print(list(G.nodes()))

print("\n")
print("="*70)
print("ARISTAS DEL GRAFO CON PESO IM")
print("="*70)

for u, v, data in G.edges(data=True):
    print(f"{u} -- {v}   peso IM = {data['weight']:.6f}")

print("\n")
print("="*70)
print("RESUMEN DEL GRAFO")
print("="*70)

print("Cantidad de nodos:", G.number_of_nodes())
print("Cantidad de aristas:", G.number_of_edges())

print("\nInterpretacion:")
print("Cada nodo representa una variable del dataset.")
print("Cada arista representa la Informacion Mutua entre dos variables.")
print("El peso de la arista corresponde al valor I(Xi;Xj).")


# -------------------------------------------------
# Dibujar grafo ponderado
# -------------------------------------------------
plt.figure(figsize=(12, 9))

pos = nx.spring_layout(G, seed=42)

nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=2200,
    font_size=11,
    font_weight="bold"
)

# Etiquetas de pesos
labels = nx.get_edge_attributes(G, "weight")
labels = {k: f"{v:.3f}" for k, v in labels.items()}

nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=labels,
    font_size=8
)

plt.title("Grafo Ponderado usando Informacion Mutua")
plt.tight_layout()
plt.savefig("grafo_ponderado_im.png", dpi=300)
plt.show()

print("\nImagen generada: grafo_ponderado_im.png")