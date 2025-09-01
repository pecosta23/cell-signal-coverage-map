import pandas as pd
import folium

# dados
df = pd.read_csv("csvs/signal_data_total2.csv", header=None, names=[
    "timestamp", "latitude", "longitude", "operatorName", "networkType", "signalStrength"
])

# centralizado na média dos pontos
m = folium.Map(location=[df["latitude"].mean(), df["longitude"].mean()], zoom_start=15)

# adiciona pontos
for _, row in df.iterrows():
    folium.CircleMarker(
        location=[row["latitude"], row["longitude"]],
        radius=5,
        popup=f"Sinal: {row['signalStrength']} dBm",
        color="blue",
        fill=True,
        fill_opacity=0.7
    ).add_to(m)

m.save("mapa_interativo.html")
print("Mapa salvo em 'mapa_interativo.html'. Abra no navegador.")
