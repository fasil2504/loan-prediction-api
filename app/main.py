from fastapi import FastAPI, Depends, Request
from sqlalchemy.orm import Session

from app.schemas import LoanRequest, LoanResponse, PredictionHistoryResponse, AddResponse, AddRequest
from app.model import load_model
from app.utils import predict_loan
from app.logger import setup_logger
from app.database import Base, engine, get_db
from app.models import LoanPrediction

app = FastAPI(
    title="Loan Approval Prediction API",
    description="FastAPI project with ML model and PostgreSQL",
    version="1.0.0"
)

logger = setup_logger()
model = load_model()

# Create tables
Base.metadata.create_all(bind=engine)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"Request: {request.method} {request.url.path}")
    response = await call_next(request)
    logger.info(f"Response status: {response.status_code}")
    return response


@app.get("/")
def home():
    logger.info("Home endpoint accessed")
    return {"message": "Loan Approval Prediction API is running"}


@app.get("/health")
def health_check():
    logger.info("Health endpoint accessed")
    return {"status": "ok"}



@app.post("/predict", response_model=LoanResponse)
def predict(request: LoanRequest, db: Session = Depends(get_db)):
    logger.info(f"Prediction request received: {request.model_dump()}")

    approved, confidence = predict_loan(
        model=model,
        age=request.age,
        income=request.income,
        credit_score=request.credit_score,
        loan_amount=request.loan_amount
    )

    prediction_record = LoanPrediction(
        age=request.age,
        income=request.income,
        credit_score=request.credit_score,
        loan_amount=request.loan_amount,
        approved=approved,
        confidence=confidence
    )

    db.add(prediction_record)
    db.commit()
    db.refresh(prediction_record)

    logger.info(
        f"Saved prediction to DB | id={prediction_record.id} | approved={approved} | confidence={confidence}"
    )

    return LoanResponse(
        approved=approved,
        confidence=confidence,
        message="Loan Approved" if approved else "Loan Rejected"
    )


@app.get("/predictions", response_model=list[PredictionHistoryResponse])
def get_predictions(db: Session = Depends(get_db)):
    records = db.query(LoanPrediction).order_by(LoanPrediction.id.desc()).all()
    return records
    
@app.post("/add", response_model=AddResponse)
def add_numbers(request: AddRequest):
    sum = request.first_number + request.second_number
    logger.info(f"Adding numbers: {request.first_number} + {request.second_number} = {sum}")
    return AddResponse(first_number=request.first_number, second_number=request.second_number, result=sum)

@app.get("/predictions/{id}")
def get_prediction(id: int, db: Session = Depends(get_db)):
    record = db.query(LoanPrediction).filter(LoanPrediction.id == id).first()
    return record
