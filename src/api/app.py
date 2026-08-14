import json

import joblib
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from src.data.load_data import load_csv, get_disease_info, get_description


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


metadata_records = load_csv("datasets/raw/disease_metadata.csv")
description_records = load_csv("datasets/sources/Disease_Description.csv")

model = joblib.load("src/models/model.joblib")

with open("src/models/symptom_columns.json") as f:
    SYMPTOM_COLUMNS = json.load(f)

with open("src/models/symptom_cooccurrence.json") as f:
    SYMPTOM_COOCCURRENCE = json.load(f)

SUGGESTION_COUNT = 6

DEFAULT_SEVERITY = "Unknown"
DEFAULT_SPECIALIST = "General Physician"
DEFAULT_FOLLOW_UP_QUESTION = (
    "Please consult a healthcare professional to confirm this diagnosis."
)
DEFAULT_DESCRIPTION = "No detailed description available for this condition yet."


class PredictRequest(BaseModel):
    symptoms: list[str]


@app.get("/")
def home():
    return {
        "message": "MediGuide AI API Running"
    }


@app.get("/symptoms")
def symptoms():
    return {
        "symptoms": SYMPTOM_COLUMNS
    }


@app.post("/suggest-symptoms")
def suggest_symptoms(request: PredictRequest):
    selected = set(request.symptoms)

    scores = {}

    for symptom in selected:
        for related_symptom, score in SYMPTOM_COOCCURRENCE.get(symptom, []):
            if related_symptom in selected:
                continue
            scores[related_symptom] = scores.get(related_symptom, 0) + score

    ranked = sorted(scores.items(), key=lambda item: item[1], reverse=True)

    return {
        "suggestions": [symptom for symptom, _ in ranked[:SUGGESTION_COUNT]]
    }


@app.post("/predict")
def predict(request: PredictRequest):
    selected = set(request.symptoms)

    symptom_vector = [
        [1 if column in selected else 0 for column in SYMPTOM_COLUMNS]
    ]

    predicted_disease = model.predict(symptom_vector)[0]

    probabilities = model.predict_proba(symptom_vector)[0]

    classes = model.classes_

    disease_info = get_disease_info(predicted_disease, metadata_records)
    description = get_description(predicted_disease, description_records) \
        or DEFAULT_DESCRIPTION

    matches = []

    for disease, probability in zip(classes, probabilities):
        matches.append({
            "disease": disease,
            "score": round(probability * 100, 1)
        })

    matches.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    matches = matches[:5]

    if disease_info is None:
        return {
            "disease": predicted_disease.title(),
            "severity": DEFAULT_SEVERITY,
            "specialist": DEFAULT_SPECIALIST,
            "question": DEFAULT_FOLLOW_UP_QUESTION,
            "description": description,
            "matches": matches
        }

    return {
        "disease": disease_info["disease"],
        "severity": disease_info["severity"],
        "specialist": disease_info["specialist"],
        "question": disease_info["follow_up_question"],
        "description": description,
        "matches": matches
    }
