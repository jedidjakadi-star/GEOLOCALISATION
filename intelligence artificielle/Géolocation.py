import folium
import requests

# ==========================
# Coordonnées
# ==========================
victoire = (-4.3379, 15.3050)   # Rond-point Victoire
gare = (-4.3006, 15.3190)       # Gare Centrale

# ==========================
# Création de la carte
# ==========================
map_k = folium.Map(
    location=victoire,
    zoom_start=13,
    tiles="OpenStreetMap"
)

# Marqueurs
folium.Marker(
    victoire,
    popup="Rond-Point Victoire",
    icon=folium.Icon(color="blue", icon="info-sign")
).add_to(map_k)

folium.Marker(
    gare,
    popup="Gare Centrale de Kinshasa",
    icon=folium.Icon(color="red", icon="train")
).add_to(map_k)

# ==========================
# Fonction OSRM pour itinéraire
# ==========================
def get_route(profile):
    url = (
        f"https://router.project-osrm.org/route/v1/{profile}/"
        f"{victoire[1]},{victoire[0]};{gare[1]},{gare[0]}"
        f"?overview=full&geometries=geojson"
    )
    response = requests.get(url)
    data = response.json()
    return data["routes"][0]["geometry"]["coordinates"]

# ==========================
# Chemin le plus court (voiture) → VERT
# ==========================
short_route = get_route("driving")

short_route_latlon = [(lat, lon) for lon, lat in short_route]

folium.PolyLine(
    short_route_latlon,
    color="green",
    weight=6,
    tooltip="Chemin le plus court (voiture)"
).add_to(map_k)

# ==========================
# Chemin le plus long (marche) → ROUGE
# ==========================
long_route = get_route("walking")

long_route_latlon = [(lat, lon) for lon, lat in long_route]

folium.PolyLine(
    long_route_latlon,
    color="red",
    weight=4,
    tooltip="Chemin le plus long (marche)"
).add_to(map_k)

# ==========================
# Sauvegarde
# ==========================
map_k.save("itineraire_victoire_gare_kinshasa.html")

print("Carte générée avec succès : itineraire_victoire_gare_kinshasa.html")
