# Cell Signal Coverage Map

I built a small Android app that logs **timestamp, latitude, longitude, operator, network type and signal strength** to CSV, then walked, biked and drove around the city collecting **~13,000 readings**. These scripts turn that data into coverage maps and suggest where new towers would help most.

👉 Result: open `mapa_antenas_otimizadas.html` (interactive Folium map).

## Analysis

| Script | What it does |
|---|---|
| `plot_strength.py` | signal strength heatmap |
| `plot_interactive.py` | interactive map of every reading |
| `plot_towers.py` | clusters weak-signal points with **DBSCAN** and proposes tower sites |
| `plot_towers_diameter.py` | draws each proposed tower's coverage radius |
| `plot_towers_shapely.py` | merges coverage polygons (**Shapely**) to measure how much of the weak area is covered |

## Stack

Kotlin (collector app) · Python · pandas · scikit-learn (DBSCAN) · Shapely · geopy · Folium · matplotlib
