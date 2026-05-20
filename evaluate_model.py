import pandas as pd
import numpy as np
import joblib
from sklearn.linear_model import LogisticRegression

# Generate realistic dataset
np.random.seed(42)
n = 5000

df = pd.DataFrame({
    'hour': np.random.randint(0, 24, n),
    'zone': np.random.randint(0, 5, n)
})

# Define hotspot zones
hotspots = [1, 2]

# Create realistic labels
def generate_crime(row):
    if row['hour'] >= 20 or row['hour'] <= 5:  # night
        if row['zone'] in hotspots:
            return 1
        return np.random.choice([0,1], p=[0.3,0.7])
    else:
        if row['zone'] in hotspots:
            return np.random.choice([0,1], p=[0.4,0.6])
        return 0

df['crime'] = df.apply(generate_crime, axis=1)

X = df[['hour', 'zone']]
y = df['crime']

model = LogisticRegression()
model.fit(X, y)

joblib.dump(model, "models/crime_model.pkl")

print("✅ Realistic model trained!")