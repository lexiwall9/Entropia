import pandas as pd
import numpy as np
import networkx as nx

# =====================================
# ETAPA 9: COMPARACION PRIM VS KRUSKAL
# =====================================

df = pd.read_csv("d9_strong.csv")

print("\n" + "="*80)
print("ETAPA 9 - COMPARACION FINAL PRIM VS KRUSKAL")
print("="*80)


# -------------------------------------
# Funcion de Informacion Mutua
# -------------------------------------
def informacion_mutua(x, y):
    n = len(x)
    im = 0

    for vx in sorted(x.unique()):
        for vy in sorted(y.unique()):

            p_xy = ((x == vx) & (y == vy)).sum() / n
            p_x = (x == vx).sum() / n
            p_y = (y == vy).sum() / n

            if p_xy > 0:
                im += p_xy * np.log2(p_xy / (p_x * p_y))

    return im


# -------------------------------------
# Construccion del grafo completo
# -------------------------------------
variables = list(df.columns)

G = nx.Graph()

for variable in variables:
    G.add_node(variable)

for i in range(len(variables)):
    for j in range(i + 1, len(variables)):
        peso = informacion_mutua(df[variables[i]], df[variables[j]])
        G.add_edge(variables[i], variables[j], weight=peso)


# -------------------------------------
# Para maxima dependencia se invierte el peso
# -------------------------------------
G_max = nx.Graph()

for u, v, data in G.edges(data=True):
    G_max.add_edge(
        u,
        v,
        weight=-data["weight"],
        original_weight=data["weight"]
    )


# -------------------------------------
# PRIM MAXIMO
# -------------------------------------
prim_temp = nx.minimum_spanning_tree(
    G_max,
    algorithm="prim",
    weight="weight"
)

prim = nx.Graph()

for u, v, data in prim_temp.edges(data=True):
    prim.add_edge(u, v, weight=data["original_weight"])


# -------------------------------------
# KRUSKAL MAXIMO
# -------------------------------------
kruskal_temp = nx.minimum_spanning_tree(
    G_max,
    algorithm="kruskal",
    weight="weight"
)

kruskal = nx.Graph()

for u, v, data in kruskal_temp.edges(data=True):
    kruskal.add_edge(u, v, weight=data["original_weight"])


# -------------------------------------
# Funcion para normalizar aristas
# -------------------------------------
def obtener_aristas(arbol):
    return {
        tuple(sorted((u, v)))
        for u, v in arbol.edges()
    }


aristas_prim = obtener_aristas(prim)
aristas_kruskal = obtener_aristas(kruskal)

peso_prim = sum(data["weight"] for _, _, data in prim.edges(data=True))
peso_kruskal = sum(data["weight"] for _, _, data in kruskal.edges(data=True))


# -------------------------------------
# Mostrar resultados PRIM
# -------------------------------------
print("\n" + "="*80)
print("ARBOL OBTENIDO POR PRIM")
print("="*80)

for u, v, data in prim.edges(data=True):
    print(f"{u} -- {v} | IM = {data['weight']:.6f}")

print("\nCantidad de aristas PRIM:", prim.number_of_edges())
print("Peso total PRIM:", round(peso_prim, 6))


# -------------------------------------
# Mostrar resultados KRUSKAL
# -------------------------------------
print("\n" + "="*80)
print("ARBOL OBTENIDO POR KRUSKAL")
print("="*80)

for u, v, data in kruskal.edges(data=True):
    print(f"{u} -- {v} | IM = {data['weight']:.6f}")

print("\nCantidad de aristas KRUSKAL:", kruskal.number_of_edges())
print("Peso total KRUSKAL:", round(peso_kruskal, 6))


# -------------------------------------
# Comparacion
# -------------------------------------
print("\n" + "="*80)
print("COMPARACION FINAL")
print("="*80)

print("Numero de nodos:", G.number_of_nodes())
print("Aristas esperadas en el arbol:", G.number_of_nodes() - 1)

print("\nPRIM:")
print("Aristas:", prim.number_of_edges())
print("Peso total:", round(peso_prim, 6))

print("\nKRUSKAL:")
print("Aristas:", kruskal.number_of_edges())
print("Peso total:", round(peso_kruskal, 6))

if aristas_prim == aristas_kruskal:
    print("\nResultado: PRIM y KRUSKAL generaron el mismo arbol.")
else:
    print("\nResultado: PRIM y KRUSKAL generaron arboles diferentes.")
    print("Sin embargo, ambos pueden ser validos si tienen el mismo peso total.")

if round(peso_prim, 6) == round(peso_kruskal, 6):
    print("Ambos arboles tienen el mismo peso total.")
else:
    print("Los arboles tienen pesos diferentes.")

print("\nValidacion:")
print("Un arbol de expansion con 9 nodos debe tener 8 aristas.")
print("PRIM y KRUSKAL cumplen esta condicion si ambos muestran 8 aristas.")


# -------------------------------------
# Guardar resumen en TXT
# -------------------------------------
with open("comparacion_prim_kruskal.txt", "w", encoding="utf-8") as f:
    f.write("ETAPA 9 - COMPARACION PRIM VS KRUSKAL\n")
    f.write("="*60 + "\n\n")

    f.write("ARBOL PRIM\n")
    for u, v, data in prim.edges(data=True):
        f.write(f"{u} -- {v} | IM = {data['weight']:.6f}\n")

    f.write(f"\nCantidad de aristas PRIM: {prim.number_of_edges()}\n")
    f.write(f"Peso total PRIM: {peso_prim:.6f}\n\n")

    f.write("ARBOL KRUSKAL\n")
    for u, v, data in kruskal.edges(data=True):
        f.write(f"{u} -- {v} | IM = {data['weight']:.6f}\n")

    f.write(f"\nCantidad de aristas KRUSKAL: {kruskal.number_of_edges()}\n")
    f.write(f"Peso total KRUSKAL: {peso_kruskal:.6f}\n\n")

    if aristas_prim == aristas_kruskal:
        f.write("Resultado: PRIM y KRUSKAL generaron el mismo arbol.\n")
    else:
        f.write("Resultado: PRIM y KRUSKAL generaron arboles diferentes.\n")
        f.write("Ambos pueden ser validos si conservan el mismo peso total.\n")

print("\nArchivo generado: comparacion_prim_kruskal.txt")