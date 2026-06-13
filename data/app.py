import streamlit as st
import pandas as pd
from utils import get_nearby_events
from recommender import recommend_events

# Load data
df = pd.read_csv("data/events.csv")

# Page config
st.set_page_config(page_title="Hyperlocal Events", layout="wide")

st.title("🌍 Hyperlocal Event Discovery Platform")

# Sidebar
st.sidebar.header("Filters")

category = st.sidebar.selectbox(
    "Category",
    ["All"] + list(df["category"].unique())
)

user_lat = st.sidebar.number_input("Latitude", value=17.3850)
user_lon = st.sidebar.number_input("Longitude", value=78.4867)

radius = st.sidebar.slider("Radius (km)", 1, 50, 10)

# Filter events
filtered_df = df.copy()

if category != "All":
    filtered_df = filtered_df[filtered_df["category"] == category]

nearby = get_nearby_events(filtered_df, user_lat, user_lon, radius)

# Display events
st.subheader("📍 Nearby Events")

if len(nearby) == 0:
    st.write("No nearby events found")
else:
    for event in nearby:
        st.markdown(f"### {event['name']}")
        st.write(f"📅 {event['date']}")
        st.write(f"📝 {event['description']}")
        st.write("---")

# Map
st.subheader("🗺️ Map View")
st.map(df[["lat", "lon"]])

# Recommendations
st.subheader("🤖 Recommended Events")

recs = recommend_events(df, category)
st.dataframe(recs[["name", "category", "date"]])

# Simple notification
if len(nearby) > 0:
    st.success("🔥 Events found near you!")