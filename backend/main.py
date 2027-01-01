
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import Base, engine, get_db
from backend.models import Company, Customer
from backend.schemas import CompanyCreate, CustomerCreate

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Ethiopian Accounting System",
    version="0.2.0"
)


@app.get("/")
def home():
    return {
        "message": "Ethiopian Accounting System",
        "status": "running"
    }


@app.get("/companies")
def get_companies(db: Session = Depends(get_db)):
    return db.query(Company).all()


@app.post("/companies")
def create_company(
    data: CompanyCreate,
    db: Session = Depends(get_db)
):
    company = Company(**data.model_dump())
    db.add(company)
    db.commit()
    db.refresh(company)
    return company


@app.get("/customers")
def get_customers(db: Session = Depends(get_db)):
    return db.query(Customer).all()


@app.post("/customers")
def create_customer(
    data: CustomerCreate,
    db: Session = Depends(get_db)
):
    company = db.query(Company).filter(
        Company.id == data.company_id
    ).first()

    if not company:
        raise HTTPException(
            status_code=404,
            detail="Company not found"
        )

    customer = Customer(**data.model_dump())
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer


@app.get("/health")
def health():
    return {"status": "healthy"}
from backend.invoices import router as invoice_router

app.include_router(invoice_router)
