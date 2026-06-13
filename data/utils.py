from geopy.distance import geodesic

def get_nearby_events(df, user_lat, user_lon, radius):
    nearby = []

    for _, row in df.iterrows():
        dist = geodesic((user_lat, user_lon), (row["lat"], row["lon"])).km
        if dist <= radius:
            nearby.append(row)

    return nearby