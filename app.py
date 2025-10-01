
import streamlit as st
import geopandas as gpd
import pandas as pd
import json
import folium
from streamlit_folium import st_folium

st.set_page_config(layout="wide")
st.title("BUS-klantenkaart")

# Laad klantgegevens
df = pd.read_excel("Selecties - Alle BUS klanten.xlsx", engine="openpyxl")
df["Postcode4"] = df["Code"].astype(str).str[:4]

# Laad GeoJSON met postcodegebieden
gdf = gpd.read_file("pc4_2020.geojson")
gdf["PC4"] = gdf["PC4"].astype(str)

# Filter alleen postcodegebieden die voorkomen in klantdata
postcode_set = set(df["Postcode4"].dropna())
gdf_filtered = gdf[gdf["PC4"].isin(postcode_set)]

# Maak interactieve kaart
m = folium.Map(location=[52.1, 5.3], zoom_start=7)

# Voeg postcodegebieden toe
def style_function(feature):
    return {
        "fillOpacity": 0.4,
        "weight": 1,
        "color": "blue"
    }

selected_postcodes = st.multiselect("Selecteer één of meerdere postcodegebieden:", sorted(postcode_set))

folium.GeoJson(
    gdf_filtered.to_json(),
    name="Postcodegebieden",
    style_function=style_function,
    tooltip=folium.GeoJsonTooltip(fields=["PC4"], aliases=["Postcodegebied"])
).add_to(m)

# Toon kaart
st_folium(m, width=1000, height=600)

# Toon klantgegevens
if selected_postcodes:
    filtered_df = df[df["Postcode4"].isin(selected_postcodes)][["Organisatie", "Plaats", "Code"]]
    st.subheader("Geselecteerde klanten")
    st.dataframe(filtered_df)
else:
    st.info("Selecteer postcodegebieden om klantgegevens te tonen.")
