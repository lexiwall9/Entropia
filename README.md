# Analisis de dependencias con informacion mutua

Proyecto academico que analiza la dependencia entre nueve variables discretas del dataset `d9_strong.csv`. Para ello se calculan entropias de Shannon e informacion mutua, se construye un grafo ponderado y se obtiene un arbol de maxima dependencia mediante los algoritmos Prim y Kruskal.

## Objetivo

Identificar las relaciones mas informativas entre las variables del dataset y comprobar si Prim y Kruskal generan la misma estructura de conexion maxima.

## Flujo del proyecto

1. Analisis de dimensiones, variables, dominios y valores faltantes.
2. Verificacion de que las variables sean discretas.
3. Calculo de la entropia de Shannon de cada variable.
4. Calculo de informacion mutua entre todos los pares.
5. Construccion de la matriz de informacion mutua.
6. Representacion de las variables mediante un grafo ponderado.
7. Obtencion del arbol de maxima dependencia con Prim.
8. Obtencion del arbol de maxima dependencia con Kruskal.
9. Comparacion y validacion de ambos resultados.

## Archivos principales

| Archivo | Descripcion |
|---|---|
| `d9_strong.csv` | Dataset de 1000 registros y 9 variables discretas. |
| `etapa1_dataset.py` | Inspeccion inicial del dataset. |
| `etapa2_discretizacion.py` | Verificacion de dominios discretos. |
| `etapa3_entropia.py` | Calculo de entropias de Shannon. |
| `etapa4_info_mutua.py` | Calculo detallado de informacion mutua. |
| `etapa5_matriz_im.py` | Generacion de la matriz y mapa de calor. |
| `etapa6_grafo.py` | Construccion del grafo ponderado. |
| `etapa7_prim.py` | Arbol de maxima dependencia con Prim. |
| `etapa8_kruskal.py` | Arbol de maxima dependencia con Kruskal. |
| `etapa9_comparacion.py` | Comparacion final de ambos algoritmos. |
| `informe.tex` | Informe academico completo en LaTeX. |

## Requisitos

- Python 3
- pandas
- NumPy
- Matplotlib
- NetworkX
- Tkinter, incluido normalmente con Python

Instalacion de dependencias:

```bash
pip install pandas numpy matplotlib networkx
```

## Ejecucion

Los scripts deben ejecutarse desde la carpeta raiz y en orden:

```bash
python etapa1_dataset.py
python etapa2_discretizacion.py
python etapa3_entropia.py
python etapa4_info_mutua.py
python etapa5_matriz_im.py
python etapa6_grafo.py
python etapa7_prim.py
python etapa8_kruskal.py
python etapa9_comparacion.py
```

Las etapas de Prim y Kruskal abren una ventana interactiva para visualizar y mover los nodos del grafo.

## Resultados principales

- El dataset contiene 1000 registros, 9 variables discretas y ningun valor faltante.
- El grafo completo contiene 9 nodos y 36 aristas.
- Las dependencias mas altas aparecen en `x7-x8`, `x6-x9`, `x3-x7`, `x4-x9`, `x2-x5` y `x1-x5`.
- Prim y Kruskal seleccionaron las mismas 8 aristas.
- Ambos arboles alcanzaron un peso total de `4.623774` bits.

Las visualizaciones generadas se encuentran en `matriz_im.png`, `grafo_ponderado_im.png`, `prim_resultado.png` y `kruskal_resultado.png`.

## Informe

El documento `informe.tex` contiene las formulas, metodologia, pseudocodigos, resultados, figuras y referencias del proyecto. Puede compilarse en Overleaf con pdfLaTeX.

## Repositorio

[github.com/lexiwall9/Entropia](https://github.com/lexiwall9/Entropia.git)
