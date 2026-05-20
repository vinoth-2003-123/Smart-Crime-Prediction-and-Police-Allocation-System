import folium
from folium.plugins import HeatMap

def create_heatmap(df):
    m = folium.Map(location=[df['Latitude'].mean(), df['Longitude'].mean()], zoom_start=11)

    heat_data = df[['Latitude', 'Longitude']].values.tolist()

    HeatMap(heat_data).add_to(m)

    return m