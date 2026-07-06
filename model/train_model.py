import os
import joblib

from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier

# Load dataset
wine = load_wine()

X = wine.data
y = wine.target

# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

# Save model
os.makedirs("model", exist_ok=True)

joblib.dump(model, "model/model.pkl")

print("Model trained successfully!")
print("Model saved at model/model.pkl")