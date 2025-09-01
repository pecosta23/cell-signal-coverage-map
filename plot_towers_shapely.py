import pandas as pd
import folium
from sklearn.cluster import DBSCAN
from shapely.geometry import Point, Polygon, MultiPolygon
from shapely.ops import unary_union
from geopy.distance import distance

# dados
df = pd.read_csv("csvs/signal_data_total2.csv", header=None, names=[
    "timestamp", "latitude", "longitude", "operatorName", "networkType", "signalStrength"
])

# pontos com sinal fraco
weak_signal = df[df["signalStrength"] < -400]

# clustering inicial
coords = weak_signal[["latitude", "longitude"]].to_numpy()
db = DBSCAN(eps=0.003, min_samples=50).fit(coords)
weak_signal = weak_signal.copy()
weak_signal.loc[:, "cluster"] = db.labels_

# raio de cobertura (em metros)
coverage_radius = 500  # 4G urbano

# mapa
m = folium.Map(location=[df["latitude"].mean(), df["longitude"].mean()], zoom_start=15)

# pontos de sinal fraco
for _, row in weak_signal.iterrows():
    folium.CircleMarker(
        location=[row["latitude"], row["longitude"]],
        radius=3,
        color="red",
        fill=True,
        fill_opacity=0.6
    ).add_to(m)

# armazenar círculos (shapely)
cluster_circles = []
for cluster_id in set(weak_signal["cluster"]):
    if cluster_id == -1:
        continue
    cluster_points = weak_signal[weak_signal["cluster"] == cluster_id]
    center_lat = cluster_points["latitude"].mean()
    center_lon = cluster_points["longitude"].mean()

    # criar círculo shapely
    point = Point(center_lon, center_lat)  # (lon, lat)
    buffer = point.buffer(coverage_radius / 111320)  # estimativa de graus por metro
    cluster_circles.append((cluster_id, cluster_points, buffer))

# unir clusters que se sobrepõem
areas = []
for cluster_id, cluster_points, buffer in cluster_circles:
    merged = False
    for i, area in enumerate(areas):
        if area.distance(buffer) < (coverage_radius / 111320):
            areas[i] = area.union(buffer)
            merged = True
            break
    if not merged:
        areas.append(buffer)

# unir todas as areas em geometria unica
union = unary_union(areas)

# union sempre iterável
if isinstance(union, Polygon):
    areas = [union]
elif isinstance(union, MultiPolygon):
    areas = list(union.geoms)
else:
    areas = []

# posicionar antenas nos centro das áreas finais
for i, area in enumerate(areas):
    centroid = area.centroid
    lat, lon = centroid.y, centroid.x

    folium.Marker(
        location=[lat, lon],
        popup=f"Antena otimizada {i+1}",
        icon=folium.Icon(color="blue", icon="signal")
    ).add_to(m)

    folium.Circle(
        location=[lat, lon],
        radius=coverage_radius,
        color="blue",
        fill=True,
        fill_opacity=0.1
    ).add_to(m)

m.save("mapa_antenas_otimizadas.html")
print("Mapa otimizado salvo")
