import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

DATA_PATH = "datasets/external/Healthcare.csv"

df = pd.read_csv(DATA_PATH)

print("Dataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nDataset Info:")
print("========== BASIC INFORMATION ==========\n")

print("Dataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nGender Distribution:")
print(df["Gender"].value_counts())

print("\nUnique Gender Values:")
print(df["Gender"].unique())

print("\nNumber of Diseases:")
print(df["Disease"].nunique())

print("\nAge Statistics:")
print(df["Age"].describe())

print("\nFirst 5 Symptoms:")
print(df["Symptoms"].head())

print("\n========== FEATURE SEPARATION ==========\n")

# Features
X = df[["Symptoms", "Age", "Gender", "Symptom_Count"]]

# Target
y = df["Disease"]

print("Feature Shape:", X.shape)
print("Target Shape:", y.shape)

print("\nFeature Columns:")
print(X.columns)

print("\nTarget Sample:")
print(y.head())

print("\n========== TRAIN-TEST SPLIT ==========\n")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training Features:", X_train.shape)
print("Testing Features :", X_test.shape)

print("Training Labels  :", y_train.shape)
print("Testing Labels   :", y_test.shape)

print("\n========== PREPROCESSOR ==========\n")

preprocessor = ColumnTransformer(
    transformers=[
        (
            "symptoms",
            TfidfVectorizer(),
            "Symptoms"
        ),
        (
            "numerical",
            StandardScaler(),
            ["Age", "Symptom_Count"]
        ),
        (
            "gender",
            OneHotEncoder(handle_unknown="ignore"),
            ["Gender"]
        )
    ]
)

print(preprocessor)

print("\n========== FEATURE ENGINEERING ==========\n")

# Learn preprocessing from training data
X_train_processed = preprocessor.fit_transform(X_train)

# Apply same preprocessing to test data
X_test_processed = preprocessor.transform(X_test)

print("Processed Training Shape:", X_train_processed.shape)
print("Processed Testing Shape :", X_test_processed.shape)

print("\n========== MODEL TRAINING ==========\n")

model = LogisticRegression(
    max_iter=1000,
    random_state=42
)

model.fit(X_train_processed, y_train)

print("Model training completed successfully!")

predictions = model.predict(X_test_processed)

accuracy = accuracy_score(y_test, predictions)

print(f"Test Accuracy: {accuracy:.4f}")

print("\nTop 10 Disease Counts:\n")
print(df["Disease"].value_counts().head(10))

print("\n========== DATASET CONSISTENCY CHECK ==========\n")

duplicate_symptoms = (
    df.groupby("Symptoms")["Disease"]
      .nunique()
      .sort_values(ascending=False)
)

print("Maximum diseases for a single symptom combination:",
      duplicate_symptoms.max())

print("\nTop 10 ambiguous symptom combinations:")
print(duplicate_symptoms.head(10))