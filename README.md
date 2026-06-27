
# 🩺 MediGuide AI

> An AI-powered disease prediction system that combines **Machine Learning**, **FastAPI**, and a modern **web interface** to assist users in identifying possible diseases based on their symptoms.

![Python](https://img.shields.io/badge/Python-3.9+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-success)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange)
![Status](https://img.shields.io/badge/Status-Active-green)

---

## 📌 Overview

MediGuide AI is an intelligent disease prediction system designed to provide symptom-based disease predictions using Machine Learning.

The project combines a FastAPI backend, a responsive frontend, and a modular ML pipeline. It is currently evolving into a scalable healthcare AI platform with an emphasis on data engineering, knowledge-base construction, and explainable predictions.

> **Disclaimer:** This project is intended for educational and research purposes only. It should **not** be used as a substitute for professional medical advice, diagnosis, or treatment.

---

# ✨ Features

- 🔍 Symptom-based disease prediction
- 🤖 Machine Learning powered by Logistic Regression
- 📊 Probability-based predictions
- ⚡ FastAPI REST API
- 💻 Interactive frontend
- 📂 Modular project architecture
- 🧠 Initial medical knowledge-base pipeline
- 📈 Data inspection & preprocessing utilities
- 🔄 Easily extendable ML pipeline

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
│   ├── raw/
│   ├── external/
│   ├── sources/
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
│   ├── data/
│   ├── data_pipeline/
│   ├── engine/
│   ├── models/
│   └── main.py
│
├── requirements.txt
└── README.md
```

---

# ⚙️ Application Workflow

```text
User
   │
   ▼
Frontend
   │
   ▼
FastAPI
   │
   ▼
Symptom Processing
   │
   ▼
Machine Learning Model
   │
   ▼
Disease Prediction
   │
   ▼
Frontend Response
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

## Run FastAPI

```bash
uvicorn src.api.app:app --reload
```

---

# 📊 Current Development Status

### ✅ Completed

- Frontend Interface
- FastAPI Backend
- Disease Prediction Engine
- Logistic Regression Model
- Probability-Based Predictions
- Dataset Loading Pipeline
- Initial Data Engineering Pipeline
- Medical Knowledge Base Structure

---

### 🚧 In Progress

- Medical Knowledge Base
- Data Standardization Pipeline
- Dataset Integration
- Feature Engineering

---

### 🎯 Planned

- Synthetic Patient Generator
- Multi-Model Benchmarking
- Explainable AI
- Follow-up Question Engine
- Advanced Disease Ranking
- Knowledge Graph Integration

---

# 🧪 Future Vision

The long-term goal of MediGuide AI is to evolve into a comprehensive medical AI platform featuring:

- Large-scale curated medical knowledge base
- Synthetic patient generation
- Explainable AI
- Advanced Machine Learning & Deep Learning models
- Clinical decision support
- Interactive diagnostic workflow

---

# 🤝 Contributions

Contributions, ideas, and suggestions are welcome.

If you find any issues or have ideas for improvement, feel free to open an issue or submit a pull request.

---

# 📄 License

This project is released for educational and research purposes.
