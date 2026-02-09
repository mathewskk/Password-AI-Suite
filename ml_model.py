import pandas as pd
import re
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


MODEL_FILE = "password_model.pkl"


# -----------------------------
# FEATURE EXTRACTION
# -----------------------------
def extract_features(password):

    return [
        len(password),  # length
        len(re.findall(r"[A-Z]", password)),  # uppercase
        len(re.findall(r"[a-z]", password)),  # lowercase
        len(re.findall(r"\d", password)),  # digits
        len(re.findall(r"[!@#$%^&*(),.?\":{}|<>]", password)),  # special chars
        int(password.islower()),
        int(password.isupper()),
        int(password.isdigit())
    ]


# -----------------------------
# TRAIN MODEL USING KAGGLE DATA
# -----------------------------
def train_model(dataset_path="data.csv"):

    print("Loading dataset...")

    data = pd.read_csv(dataset_path, on_bad_lines='skip')

    # Remove missing values
    data.dropna(inplace=True)

    # Convert passwords to string
    data['password'] = data['password'].astype(str)

    print("Extracting features...")

    X = data['password'].apply(extract_features).tolist()
    y = data['strength']

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    print("Training ML model...")

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    # Accuracy check
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    print(f"Model Accuracy: {accuracy:.2f}")

    # Save model
    joblib.dump(model, MODEL_FILE)

    return model


# -----------------------------
# LOAD MODEL (If Already Trained)
# -----------------------------
def load_model():

    try:
        model = joblib.load(MODEL_FILE)
        return model
    except:
        return train_model()


# -----------------------------
# PREDICTION FUNCTION
# -----------------------------
def predict_password_strength(model, password):

    features = [extract_features(password)]
    return model.predict(features)[0]
