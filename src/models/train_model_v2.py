import json
import time

import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

DATA_PATH = "datasets/sources/Final_Augmented_dataset_Diseases_and_Symptoms.csv"
MIN_SAMPLES_PER_CLASS = 5

data = pd.read_csv(DATA_PATH)
print("Dataset Shape:", data.shape)

# Drop diseases with too few samples to stratify a train/test split
counts = data["diseases"].value_counts()
keep = counts[counts >= MIN_SAMPLES_PER_CLASS].index
data = data[data["diseases"].isin(keep)]
print("After dropping rare classes (<%d samples): %s, diseases: %d" % (
    MIN_SAMPLES_PER_CLASS, data.shape, data["diseases"].nunique()
))

symptom_columns = [c for c in data.columns if c != "diseases"]

X = data[symptom_columns]
y = data["diseases"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))

t0 = time.time()
model = LogisticRegression(max_iter=200, n_jobs=-1)
model.fit(X_train, y_train)
print("Fit time:", round(time.time() - t0, 1), "s")

predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
print(f"Test Accuracy: {accuracy * 100:.2f}%")

# Save model + the exact symptom column order the model expects as input
joblib.dump(model, "src/models/model.joblib")

with open("src/models/symptom_columns.json", "w") as f:
    json.dump(symptom_columns, f)

print("\nModel and symptom column list saved successfully!")
