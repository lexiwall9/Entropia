import pandas as pd
import numpy as np
import networkx as nx
import tkinter as tk

# =====================================
# ETAPA 8: ALGORITMO KRUSKAL
# =====================================

df = pd.read_csv("d9_strong.csv")

print("\n" + "="*80)
print("ETAPA 8 - ALGORITMO KRUSKAL")
print("="*80)

# -------------------------------------
# Función de Información Mutua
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
# Construcción del grafo completo
# -------------------------------------
variables = list(df.columns)
G = nx.Graph()

for variable in variables:
    G.add_node(variable)

for i in range(len(variables)):
    for j in range(i + 1, len(variables)):
        peso = informacion_mutua(df[variables[i]], df[variables[j]])
        G.add_edge(variables[i], variables[j], weight=peso)

print("\nNodos:")
print(list(G.nodes()))

print("\nCantidad de nodos:", G.number_of_nodes())
print("Cantidad de aristas:", G.number_of_edges())


# =====================================
# KRUSKAL MÍNIMO
# =====================================

kruskal_min = nx.minimum_spanning_tree(
    G,
    algorithm="kruskal",
    weight="weight"
)

print("\n" + "="*80)
print("RESULTADO KRUSKAL - ARBOL DE EXPANSION MINIMA")
print("="*80)

costo_min = 0

for u, v, data in kruskal_min.edges(data=True):
    peso = data["weight"]
    costo_min += peso
    print(f"{u} -- {v} | peso IM = {peso:.6f}")

print(f"\nCosto total KRUSKAL mínimo = {costo_min:.6f}")


# =====================================
# KRUSKAL MÁXIMO
# =====================================

G_max = nx.Graph()

for u, v, data in G.edges(data=True):
    G_max.add_edge(
        u,
        v,
        weight=-data["weight"],
        original_weight=data["weight"]
    )

kruskal_max_temp = nx.minimum_spanning_tree(
    G_max,
    algorithm="kruskal",
    weight="weight"
)

kruskal_max = nx.Graph()

for u, v, data in kruskal_max_temp.edges(data=True):
    kruskal_max.add_edge(
        u,
        v,
        weight=data["original_weight"]
    )

print("\n" + "="*80)
print("RESULTADO KRUSKAL - ARBOL DE MAXIMA DEPENDENCIA")
print("="*80)

costo_max = 0

for u, v, data in kruskal_max.edges(data=True):
    peso = data["weight"]
    costo_max += peso
    print(f"{u} -- {v} | peso IM = {peso:.6f}")

print(f"\nPeso total KRUSKAL máximo = {costo_max:.6f}")


# =====================================
# ORDENAMIENTO DE ARISTAS PARA PORTAFOLIO
# =====================================

print("\n" + "="*80)
print("ARISTAS ORDENADAS DE MAYOR A MENOR IM")
print("="*80)

aristas_ordenadas = sorted(
    G.edges(data=True),
    key=lambda e: e[2]["weight"],
    reverse=True
)

for i, (u, v, data) in enumerate(aristas_ordenadas, start=1):
    print(f"{i:02d}. {u} -- {v} | IM = {data['weight']:.6f}")


# =====================================
# VISUALIZACIÓN INTERACTIVA
# =====================================

WIDTH = 1100
HEIGHT = 750
NODE_RADIUS = 25

root = tk.Tk()
root.title("Etapa 8 - KRUSKAL Interactivo")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack(fill=tk.BOTH, expand=True)

pos_nx = nx.spring_layout(G, seed=42)

positions = {}

for nodo, pos in pos_nx.items():
    x = int((pos[0] + 1) * WIDTH / 2)
    y = int((pos[1] + 1) * HEIGHT / 2)
    positions[nodo] = [x, y]

selected_node = None


def draw_graph():
    canvas.delete("all")

    # Aristas del grafo completo
    for u, v, data in G.edges(data=True):
        x1, y1 = positions[u]
        x2, y2 = positions[v]
        peso = data["weight"]

        canvas.create_line(
            x1, y1, x2, y2,
            fill="#CCCCCC",
            width=1
        )

        mx = (x1 + x2) / 2
        my = (y1 + y2) / 2

        canvas.create_text(
            mx, my,
            text=f"{peso:.3f}",
            font=("Arial", 7),
            fill="#777777"
        )

    # Aristas seleccionadas por KRUSKAL máximo
    for u, v, data in kruskal_max.edges(data=True):
        x1, y1 = positions[u]
        x2, y2 = positions[v]
        peso = data["weight"]

        canvas.create_line(
            x1, y1, x2, y2,
            fill="#009900",
            width=4
        )

        mx = (x1 + x2) / 2
        my = (y1 + y2) / 2

        canvas.create_text(
            mx, my - 12,
            text=f"{peso:.3f}",
            font=("Arial", 9, "bold"),
            fill="#009900"
        )

    # Nodos
    for nodo, (x, y) in positions.items():
        canvas.create_oval(
            x - NODE_RADIUS,
            y - NODE_RADIUS,
            x + NODE_RADIUS,
            y + NODE_RADIUS,
            fill="#4DA3FF",
            outline="#003366",
            width=2
        )

        canvas.create_text(
            x,
            y,
            text=nodo,
            font=("Arial", 11, "bold"),
            fill="white"
        )

    canvas.create_text(
        WIDTH / 2,
        25,
        text="KRUSKAL - Árbol de Máxima Dependencia basado en Información Mutua",
        font=("Arial", 16, "bold"),
        fill="#222222"
    )

    canvas.create_text(
        WIDTH / 2,
        50,
        text="Aristas verdes = seleccionadas por KRUSKAL | Aristas grises = grafo completo",
        font=("Arial", 10),
        fill="#555555"
    )


def get_node_at_position(x, y):
    for nodo, (nx_, ny_) in positions.items():
        distancia = ((x - nx_) ** 2 + (y - ny_) ** 2) ** 0.5

        if distancia <= NODE_RADIUS:
            return nodo

    return None


def on_mouse_press(event):
    global selected_node
    selected_node = get_node_at_position(event.x, event.y)


def on_mouse_drag(event):
    if selected_node is not None:
        positions[selected_node] = [event.x, event.y]
        draw_graph()


def on_mouse_release(event):
    global selected_node
    selected_node = None


canvas.bind("<ButtonPress-1>", on_mouse_press)
canvas.bind("<B1-Motion>", on_mouse_drag)
canvas.bind("<ButtonRelease-1>", on_mouse_release)

draw_graph()
root.mainloop()