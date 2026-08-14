import json
import time

import numpy as np
import pandas as pd

DATA_PATH = "datasets/sources/Final_Augmented_dataset_Diseases_and_Symptoms.csv"
OUTPUT_PATH = "src/models/symptom_cooccurrence.json"
TOP_K = 10
MIN_SIMILARITY = 0.05

t0 = time.time()
data = pd.read_csv(DATA_PATH)
print("Loaded:", data.shape, "in", round(time.time() - t0, 1), "s")

symptom_columns = [c for c in data.columns if c != "diseases"]
matrix = data[symptom_columns].to_numpy(dtype=np.float32)

t0 = time.time()
cooccurrence = matrix.T @ matrix
frequency = np.diag(cooccurrence)

denom = np.sqrt(np.outer(frequency, frequency))
similarity = np.divide(
    cooccurrence, denom,
    out=np.zeros_like(cooccurrence),
    where=denom != 0,
)
np.fill_diagonal(similarity, 0)
print("Computed similarity matrix in", round(time.time() - t0, 1), "s")

related = {}
for i, symptom in enumerate(symptom_columns):
    row = similarity[i]
    top_idx = np.argsort(row)[::-1][:TOP_K]
    related[symptom] = [
        [symptom_columns[j], round(float(row[j]), 4)]
        for j in top_idx
        if row[j] >= MIN_SIMILARITY
    ]

with open(OUTPUT_PATH, "w") as f:
    json.dump(related, f)

print("Saved symptom co-occurrence map to", OUTPUT_PATH)
