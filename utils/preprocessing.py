import pandas as pd
import numpy as np

def load_data(path):
    df = pd.read_csv(path)

    df = df[['Date', 'Primary Type', 'Latitude', 'Longitude']].dropna()

    df['Date'] = pd.to_datetime(df['Date'])
    df['hour'] = df['Date'].dt.hour

    # Create GRID ZONES (important improvement)
    df['lat_bin'] = pd.cut(df['Latitude'], bins=20, labels=False)
    df['lon_bin'] = pd.cut(df['Longitude'], bins=20, labels=False)

    df['zone'] = df['lat_bin'] * 20 + df['lon_bin']

    return df