from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def predict_diseases(user_symptoms, symptom_records):
    symptom_texts = [record["symptoms"] for record in symptom_records]

    vectorizer = TfidfVectorizer()

    symptom_vectors = vectorizer.fit_transform(symptom_texts)
    user_vector = vectorizer.transform([user_symptoms])

    similarities = cosine_similarity(user_vector, symptom_vectors)[0]

    disease_scores = {}

    for similarity, record in zip(similarities, symptom_records):
        disease = record["disease"]

        if disease not in disease_scores:
            disease_scores[disease] = similarity
        else:
            disease_scores[disease] = max(
                disease_scores[disease],
                similarity
            )

    matches = sorted(
        disease_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return matches[:3]