import folium
import pandas
from folium.features import DivIcon

data = pandas.read_csv("data/origen-destino.csv")
#Converting from a pandas series object to a list:
lator = list(data["Latitud_orig"])
lonor = list(data["Longitud_orig"])
latdes = list(data["Latitud_dest"])
londes = list(data["Longitud_dest"])

map = folium.Map([19.436255, -99.123114], zoom_start=11, tiles='https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}', attr='Tiles &copy; Esri &mdash; Source: Esri, DeLorme, NAVTEQ, USGS, Intermap, iPC, NRCAN, Esri Japan, METI, Esri China (Hong Kong), Esri (Thailand), TomTom, 2012')
#providers:
#https://python-visualization.github.io/folium/latest/getting_started.html
#https://leaflet-extras.github.io/leaflet-providers/preview/
#Cluster:
#https://python-visualization.github.io/folium/latest/user_guide/plugins/marker_cluster.html

# Creating a feature group
fgorigen = folium.FeatureGroup(name="origen")
# Adding markers
for lt, ln in zip(lator, lonor):    #The zip() function takes two or more iterables, aggregates them in a tuple, and return it.
    fgorigen.add_child(folium.CircleMarker(location=[lt, ln], radius=6, fill_color="red", color='red', fill_opacity=0.7))
map.add_child(fgorigen)

fgdestino = folium.FeatureGroup(name="destino")
for lt, ln in zip (latdes, londes):
    fgdestino.add_child(folium.CircleMarker(location=[lt, ln], radius=6, fill_color="green", color='green', fill_opacity=0.7))
map.add_child(fgdestino)

map.add_child(folium.LayerControl())

map.save("templates/map.html")