import pandas as pd


def predict_loan(model, age: int, income: float, credit_score: int, loan_amount: float):
    input_data = pd.DataFrame([{
        "age": age,
        "income": income,
        "credit_score": credit_score,
        "loan_amount": loan_amount
    }])

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0].max()

    return bool(prediction), float(round(probability, 4))