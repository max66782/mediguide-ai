
# 🩺 MediGuide AI

> An AI-powered disease prediction system that combines **Machine Learning**, **FastAPI**, and a modern **web interface** to assist users in identifying possible diseases based on their symptoms.

![Python](https://img.shields.io/badge/Python-3.9+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-success)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange)
![Status](https://img.shields.io/badge/Status-Active-green)

---

## 📌 Overview

MediGuide AI is an intelligent disease prediction system that predicts likely diseases from a set of selected symptoms. A Logistic Regression model, trained on ~247K labeled symptom records across 721 diseases, drives a FastAPI backend with a lightweight HTML/CSS/JS frontend.

> **Disclaimer:** This project is intended for educational and research purposes only. It should **not** be used as a substitute for professional medical advice, diagnosis, or treatment.

---

# ✨ Features

- 🔍 Symptom-based disease prediction across 721 diseases
- 🤖 Machine Learning powered by Logistic Regression (~87% held-out test accuracy)
- 📊 Probability-based top-5 disease matches
- 🧩 Related-symptom suggestions ("you might also have...") based on symptom co-occurrence
- 📖 Disease descriptions where available
- ⚡ FastAPI REST API
- 💻 Interactive frontend with symptom autocomplete

---

# 🛠 Tech Stack

| Category         | Technologies          |
| ---------------- | --------------------- |
| Language         | Python                |
| Backend          | FastAPI               |
| Machine Learning | Scikit-learn          |
| Data Processing  | Pandas, NumPy         |
| Frontend         | HTML, CSS, JavaScript |
| Model            | Logistic Regression   |

---

# 📁 Project Structure

```text
mediguide-ai/
│
├── datasets/
│   ├── raw/               # disease_metadata.csv (severity/specialist/follow-up)
│   ├── external/          # supplementary datasets
│   ├── sources/           # training data + disease descriptions
│   └── knowledge_base/
│
├── frontend/
│   ├── screenshots/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── src/
│   ├── api/
│   │   └── app.py               # FastAPI app: /symptoms, /predict, /suggest-symptoms
│   ├── data/
│   │   └── load_data.py         # CSV loading + metadata/description lookups
│   └── models/
│       ├── train_model_v2.py            # trains the Logistic Regression model
│       ├── build_symptom_cooccurrence.py  # builds the symptom suggestion map
│       ├── model.joblib                 # trained model (gitignored)
│       ├── symptom_columns.json         # symptom feature order the model expects
│       └── symptom_cooccurrence.json    # precomputed symptom similarity map
│
├── requirements.txt
└── README.md
```

---

# ⚙️ Application Workflow

```text
User selects symptoms in the frontend
   │
   ▼
FastAPI (/predict)
   │
   ▼
Symptom vector built from symptom_columns.json
   │
   ▼
Logistic Regression model → top-5 disease probabilities
   │
   ▼
Metadata + description lookup (when available)
   │
   ▼
Frontend renders matches, severity, specialist, description
```

---

# 📸 Screenshots

## Home Page

![Home](frontend/screenshots/Home.png)

---

## Prediction Page

![Prediction](frontend/screenshots/Prediction.png)

---

# 🚀 Getting Started

## Clone Repository

```bash
git clone https://github.com/<your-username>/mediguide-ai.git
cd mediguide-ai
```

## Create Virtual Environment

```bash
python -m venv venv
```

### macOS/Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Train the Model

The trained model artifacts (`model.joblib`, `symptom_columns.json`) are gitignored, so generate them locally before running the API:

```bash
python src/models/train_model_v2.py
python src/models/build_symptom_cooccurrence.py
```

This requires `datasets/sources/Final_Augmented_dataset_Diseases_and_Symptoms.csv`, which is not committed to the repo due to its size (~190MB) — obtain it separately and place it under `datasets/sources/`.

---

## Run the Backend

```bash
uvicorn src.api.app:app --reload
```

The API runs at `http://127.0.0.1:8000`.

## Run the Frontend

From the `frontend/` directory, serve the static files (e.g. `python -m http.server 5500`) and open `index.html` in your browser. The frontend expects the API at `http://127.0.0.1:8000` (see `API_BASE` in `frontend/script.js`).

---

## API Endpoints

| Method | Endpoint             | Description                                              |
| ------ | --------------------- | --------------------------------------------------------- |
| GET    | `/`                   | Health check                                               |
| GET    | `/symptoms`           | List of all symptoms the model accepts                     |
| POST   | `/predict`            | Predict top-5 diseases from a list of selected symptoms    |
| POST   | `/suggest-symptoms`   | Suggest related symptoms based on the current selection    |

---

# 📊 Current Development Status

### ✅ Completed

- FastAPI backend with `/symptoms`, `/predict`, `/suggest-symptoms`
- Logistic Regression model across 721 diseases (~87% test accuracy)
- Probability-based top-5 disease matches
- Related-symptom suggestions via symptom co-occurrence
- Interactive frontend with symptom autocomplete

---

### 🚧 Known Gaps

- Severity/specialist metadata (`disease_metadata.csv`) only covers a handful of diseases; most predictions fall back to generic defaults
- Disease descriptions (`Disease_Description.csv`) only cover ~40 of the 721 predicted diseases
- No automated test coverage
- CORS is currently open to all origins (`allow_origins=["*"]`) — fine for local dev, should be restricted before any real deployment

---

### 🎯 Planned

- Expand disease metadata/description coverage
- Automated tests for prediction and suggestion logic
- Explainable AI (why a disease was predicted from the given symptoms)
- Advanced disease ranking

---

# 🤝 Contributions

Contributions, ideas, and suggestions are welcome.

If you find any issues or have ideas for improvement, feel free to open an issue or submit a pull request.

---

# 📄 License

This project is released for educational and research purposes.
