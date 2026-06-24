from data.load_data import load_csv, get_disease_info
from engine.predictor import predict_diseases


symptom_records = load_csv("datasets/raw/symptoms.csv")
metadata_records = load_csv("datasets/raw/disease_metadata.csv")

user_symptoms = input("Enter symptoms: ")

matches = predict_diseases(user_symptoms, symptom_records)
matches = [(disease, score) for disease, score in matches if score > 0]

if matches:
    print("\nTop Matches:")

    for disease_name, score in matches:
        print(f"- {disease_name} ({score:.3f})")

    top_disease = matches[0][0]
    disease_info = get_disease_info(top_disease, metadata_records)

    if disease_info is None:
        print("Disease metadata not found.")
        exit()

    print("\nPredicted Disease:", disease_info["disease"])
    print("Severity:", disease_info["severity"])
    print("Specialist:", disease_info["specialist"])
    print("Follow-up Question:", disease_info["follow_up_question"])
else:
    print("No matching disease found.")