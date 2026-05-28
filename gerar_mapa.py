import pandas as pd
import folium
from folium.plugins import MarkerCluster, Fullscreen, MeasureControl, MiniMap
from collections import Counter
from html import escape

ARQUIVO = "hoje_28-05-2026.xlsx"
ABA = "Planilha1"
SAIDA = "mapa_projetos.html"

df = pd.read_excel(ARQUIVO, sheet_name=ABA)

# Limpeza das coordenadas
df["Técnico"] = df["Técnico"].fillna("Não informado").astype(str).str.strip()
df["Projeto"] = df["Projeto"].astype(str).str.strip()
df["Parceira"] = df["Parceira"].fillna("Não informado").astype(str).str.strip()
df["Longitude"] = pd.to_numeric(df["Longitude"].astype(str).str.replace(",", "."), errors="coerce")
df["Latitude"] = pd.to_numeric(df["Latitude"].astype(str).str.replace(",", "."), errors="coerce")
df = df.dropna(subset=["Latitude", "Longitude"])
df = df[(df["Latitude"].between(-90, 90)) & (df["Longitude"].between(-180, 180))]

lat_media = df["Latitude"].mean()
lon_media = df["Longitude"].mean()

mapa = folium.Map(location=[lat_media, lon_media], zoom_start=10, control_scale=True, tiles="CartoDB positron")
folium.TileLayer("OpenStreetMap", name="OpenStreetMap").add_to(mapa)
folium.TileLayer("CartoDB dark_matter", name="Modo escuro").add_to(mapa)
Fullscreen(position="topright").add_to(mapa)
MeasureControl(position="topleft", primary_length_unit="meters", primary_area_unit="sqmeters").add_to(mapa)
MiniMap(toggle_display=True, minimized=True).add_to(mapa)

contagem_tecnicos = Counter(df["Técnico"])
cores = ["red", "blue", "green", "orange", "purple", "cadetblue", "darkred", "darkblue", "darkgreen", "pink", "lightblue", "lightgreen", "beige", "darkpurple"]
tecnicos = sorted(df["Técnico"].unique())
mapa_cores = {tec: cores[i % len(cores)] for i, tec in enumerate(tecnicos)}
camadas = {}
for tec in tecnicos:
    grupo = folium.FeatureGroup(name=f"Técnico: {tec} ({contagem_tecnicos[tec]})", show=True)
    grupo.add_to(mapa)
    camadas[tec] = MarkerCluster(name=f"Cluster {tec}").add_to(grupo)

for _, row in df.iterrows():
    nec = "-" if pd.isna(row.get("NEC")) else f"{float(row['NEC']):.2f}".replace(".", ",")
    popup = f"""
    <div style="font-family: Arial, sans-serif; width: 280px;">
      <div style="background:#E61400;color:white;padding:8px 10px;border-radius:8px 8px 0 0;font-weight:bold;">{escape(str(row['Projeto']))}</div>
      <div style="padding:10px;border:1px solid #ddd;border-top:0;border-radius:0 0 8px 8px;line-height:1.55;">
        <b>Técnico:</b> {escape(str(row['Técnico']))}<br>
        <b>Parceira:</b> {escape(str(row['Parceira']))}<br>
        <b>NEC:</b> {nec}<br>
        <b>Latitude:</b> {row['Latitude']:.8f}<br>
        <b>Longitude:</b> {row['Longitude']:.8f}
      </div>
    </div>
    """
    folium.Marker(
        location=[row["Latitude"], row["Longitude"]],
        popup=folium.Popup(popup, max_width=320),
        tooltip=f"{row['Técnico']} • {row['Projeto']}",
        icon=folium.Icon(color=mapa_cores[row["Técnico"]], icon="wrench", prefix="fa")
    ).add_to(camadas[row["Técnico"]])

folium.LayerControl(collapsed=False).add_to(mapa)
mapa.save(SAIDA)
print(f"Mapa gerado com sucesso: {SAIDA}")
