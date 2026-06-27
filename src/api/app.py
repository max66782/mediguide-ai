from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import joblib
from src.data.load_data import load_csv, get_disease_info
from src.engine.predictor import predict_diseases


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


symptom_records = load_csv("datasets/raw/symptoms.csv")
metadata_records = load_csv("datasets/raw/disease_metadata.csv")

model = joblib.load("src/models/model.joblib")
vectorizer = joblib.load("src/models/vectorizer.joblib")

@app.get("/")
def home():
    return {
        "message": "MediGuide AI API Running"
    }




@app.get("/predict")
def predict(symptoms: str):

    symptom_vector = vectorizer.transform([symptoms])

    predicted_disease = model.predict(symptom_vector)[0]

    probabilities = model.predict_proba(symptom_vector)[0]

    classes = model.classes_

    disease_info = get_disease_info(
        predicted_disease,
        metadata_records
    )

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


    return {
        "disease": disease_info["disease"],
        "severity": disease_info["severity"],
        "specialist": disease_info["specialist"],
        "question": disease_info["follow_up_question"],
        "matches": matches
    }