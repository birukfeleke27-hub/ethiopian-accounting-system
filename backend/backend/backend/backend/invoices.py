
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models import Invoice, Company, Customer

router = APIRouter(prefix="/invoices", tags=["Invoices"])


@router.post("/")
def create_invoice(
    invoice_number: str,
    company_id: int,
    customer_id: int,
    subtotal: float,
    db: Session = Depends(get_db)
):
    if subtotal <= 0:
        raise HTTPException(400, "Subtotal must be positive")

    company = db.query(Company).filter(
        Company.id == company_id
    ).first()

    customer = db.query(Customer).filter(
        Customer.id == customer_id,
        Customer.company_id == company_id
    ).first()

    if not company or not customer:
        raise HTTPException(404, "Company or customer not found")

    vat_rate = 15.0
    vat_amount = round(subtotal * vat_rate / 100, 2)
    total = round(subtotal + vat_amount, 2)

    invoice = Invoice(
        invoice_number=invoice_number,
        company_id=company_id,
        customer_id=customer_id,
        subtotal=subtotal,
        vat_rate=vat_rate,
        vat_amount=vat_amount,
        total_amount=total
    )

    db.add(invoice)
    db.commit()
    db.refresh(invoice)

    return invoice


@router.get("/")
def get_invoices(db: Session = Depends(get_db)):
    return db.query(Invoice).all()
