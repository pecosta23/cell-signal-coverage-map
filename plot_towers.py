import pandas as pd
import folium
from sklearn.cluster import DBSCAN
import numpy as np

# dados
df = pd.read_csv("csvs/signal_data_total.csv", header=None, names=[
    "timestamp", "latitude", "longitude", "operatorName", "networkType", "signalStrength"
])

# pontos com sinal fraco
weak_signal = df[df["signalStrength"] < -900]

# dados para clustering (lat, lon)
coords = weak_signal[["latitude", "longitude"]].to_numpy()

# DBSCAN (eps em graus ≈ 100m se eps=0.001, ajuste conforme necessário)
db = DBSCAN(eps=0.001, min_samples=5).fit(coords)
weak_signal["cluster"] = db.labels_

# Criar mapa centralizado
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

# marcadores para os centros dos clusters (possíveis antenas)
for cluster_id in set(weak_signal["cluster"]):
    if cluster_id == -1:  # ruído do DBSCAN
        continue
    cluster_points = weak_signal[weak_signal["cluster"] == cluster_id]
    center_lat = cluster_points["latitude"].mean()
    center_lon = cluster_points["longitude"].mean()
    folium.Marker(
        location=[center_lat, center_lon],
        popup=f"Possível antena - Cluster {cluster_id}",
        icon=folium.Icon(color="blue", icon="signal")
    ).add_to(m)

# save
m.save("mapa_antenas.html")
print("Mapa salvo em 'mapa_antenas.html'. Abra no navegador.")
