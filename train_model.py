from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pandas as pd
import joblib
import os

data = pd.DataFrame({
    "age": [25, 35, 45, 23, 52, 43, 36, 28, 40, 50],
    "income": [30000, 50000, 80000, 25000, 90000, 65000, 70000, 40000, 60000, 85000],
    "credit_score": [600, 650, 700, 580, 750, 720, 710, 640, 690, 740],
    "loan_amount": [10000, 15000, 20000, 8000, 25000, 18000, 17000, 12000, 16000, 22000],
    "loan_approved": [0, 1, 1, 0, 1, 1, 1, 0, 1, 1]
})

X = data[["age", "income", "credit_score", "loan_amount"]]
y = data["loan_approved"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/loan_model.pkl")

print("Model trained and saved as model/loan_model.pkl")