import requests
import matplotlib.pyplot as plt

# 🔹 Substituir pelo ID do canal fornecido pela turma
CHANNEL_ID = "SEU_CHANNEL_ID"
READ_API_KEY = "SUA_API_KEY"  # se for público pode deixar vazio
URL = f"https://api.thingspeak.com/channels/{CHANNEL_ID}/feeds.json?results=50"

# 1) Buscar dados
response = requests.get(URL)
data = response.json()

feeds = data["feeds"]

# 2) Extrair dados de umidade e temperatura
timestamps = [feed["created_at"] for feed in feeds]
umidade = [float(feed["field1"]) if feed["field1"] else None for feed in feeds]
temperatura = [float(feed["field2"]) if feed["field2"] else None for feed in feeds]

# 3) Plotar gráficos
plt.figure(figsize=(10,5))

plt.subplot(2,1,1)
plt.plot(timestamps, umidade, marker="o", color="blue")
plt.title("Umidade (%)")
plt.xticks(rotation=30)
plt.grid()

plt.subplot(2,1,2)
plt.plot(timestamps, temperatura, marker="s", color="red")
plt.title("Temperatura (°C)")
plt.xticks(rotation=30)
plt.grid()

plt.tight_layout()
plt.show()
