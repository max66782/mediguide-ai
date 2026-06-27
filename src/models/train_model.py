import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
import joblib



# Load dataset
data = pd.read_csv("datasets/raw/symptoms.csv")

print(data.head())

print("\nShape:", data.shape)

# Features (Input)
X = data["symptoms"]

# Labels (Output)
y = data["disease"]

print("\nFeatures (X):")
print(X.head())

print("\nLabels (y):")
print(y.head())

# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))

# Convert text into numerical vectors

vectorizer = TfidfVectorizer()

X_train_vector = vectorizer.fit_transform(X_train)
X_test_vector = vectorizer.transform(X_test)

print("\nTraining Vector Shape:", X_train_vector.shape)
print("Testing Vector Shape:", X_test_vector.shape)

# Create model
model = LogisticRegression()

# Train model
model.fit(X_train_vector, y_train)

print("\nModel trained successfully!")

# Predict on test data
y_pred = model.predict(X_test_vector)

print("\nActual Labels:")
print(list(y_test))

print("\nPredicted Labels:")
print(list(y_pred))

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print(f"\nAccuracy: {accuracy * 100:.2f}%")

cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print(cm)

# Save trained model
joblib.dump(model, "src/models/model.joblib")

# Save TF-IDF vectorizer
joblib.dump(vectorizer, "src/models/vectorizer.joblib")

print("\nModel and vectorizer saved successfully!")