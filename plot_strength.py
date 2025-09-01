import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("csvs/signal_data_total2.csv", header=None, names=[
    "timestamp", "latitude", "longitude", "operatorName", "networkType", "signalStrength"
])

df["datetime"] = pd.to_datetime(df["timestamp"], unit="ms", utc=True)
df["datetime"] = df["datetime"].dt.tz_convert("America/Sao_Paulo")

plt.figure(figsize=(8,8))
sc = plt.scatter(df["longitude"], df["latitude"], c=df["signalStrength"], cmap="viridis", s=50)

plt.title("Trajetória geográfica com intensidade do sinal")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.colorbar(sc, label="Intensidade do sinal (dBm)")
plt.grid(True)
plt.tight_layout()
plt.show()
