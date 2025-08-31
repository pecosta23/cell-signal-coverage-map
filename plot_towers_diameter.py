import pandas as pd
import folium
from sklearn.cluster import DBSCAN
from geopy.distance import distance

# dados
df = pd.read_csv("csvs/signal_data_total.csv", header=None, names=[
    "timestamp", "latitude", "longitude", "operatorName", "networkType", "signalStrength"
])

# pontos com sinal fraco
weak_signal = df[df["signalStrength"] < -100]

# dados para clustering
coords = weak_signal[["latitude", "longitude"]].to_numpy()
db = DBSCAN(eps=0.002, min_samples=5).fit(coords)  # tolerância
weak_signal["cluster"] = db.labels_

# mapa
m = folium.Map(location=[df["latitude"].mean(), df["longitude"].mean()], zoom_start=15)

# pontos de sinal fraco
for _, row in weak_signal.iterrows():
    folium.CircleMarker(
        location=[row["latitude"], row["longitude"]],
        radius=4,
        color="red",
        fill=True,
        fill_opacity=0.6
    ).add_to(m)

# raio de cobertura (metros)
coverage_radius = 500  # 4G urbano
# coverage_radius = 300  # 5G Sub-6
# coverage_radius = 100  # 5G mmWave

# antenas
for cluster_id in set(weak_signal["cluster"]):
    if cluster_id == -1:
        continue
    cluster_points = weak_signal[weak_signal["cluster"] == cluster_id]
    center_lat = cluster_points["latitude"].mean()
    center_lon = cluster_points["longitude"].mean()

    # marcador no centro
    folium.Marker(
        location=[center_lat, center_lon],
        popup=f"Antena sugerida (Cluster {cluster_id})",
        icon=folium.Icon(color="blue", icon="signal")
    ).add_to(m)

    # círculo de cobertura
    folium.Circle(
        location=[center_lat, center_lon],
        radius=coverage_radius,
        color="blue",
        fill=True,
        fill_opacity=0.1
    ).add_to(m)

m.save("mapa_antenas_realista.html")
print("Mapa salvo em 'mapa_antenas_realista.html'.")
