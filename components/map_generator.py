import folium


def create_trip_map(locations: list, center: tuple = None) -> folium.Map:
    """
    Create a Folium map with markers for trip locations.
    locations: list of dicts with 'lat', 'lon', 'title', 'description' keys.
    """
    if not locations:
        m = folium.Map(location=[20.5937, 78.9629], zoom_start=5)
        return m

    if center is None:
        center_lat = sum(loc["lat"] for loc in locations) / len(locations)
        center_lon = sum(loc["lon"] for loc in locations) / len(locations)
        center = (center_lat, center_lon)

    m = folium.Map(location=center, zoom_start=12, tiles="CartoDB dark_matter")

    colors = ["lightgreen", "lightblue", "orange", "purple", "pink", "red", "cadetblue", "darkgreen", "darkblue", "beige"]

    for i, loc in enumerate(locations):
        color = colors[i % len(colors)]
        icon = "star" if loc.get("is_hidden_gem") else "info-sign"
        folium.Marker(
            location=[loc["lat"], loc["lon"]],
            popup=folium.Popup(
                f"<b>{loc.get('title', '')}</b><br>{loc.get('description', '')}",
                max_width=250,
            ),
            tooltip=loc.get("title", ""),
            icon=folium.Icon(color=color, icon=icon, prefix="glyphicon"),
        ).add_to(m)

    # Draw route line
    if len(locations) > 1:
        coords = [[loc["lat"], loc["lon"]] for loc in locations]
        folium.PolyLine(coords, weight=3, color="#4dd0c8", opacity=0.8, dash_array="10").add_to(m)

    return m
