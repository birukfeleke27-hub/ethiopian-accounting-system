
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from backend.database import Base


class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    tin = Column(String(50), unique=True, nullable=True)
    email = Column(String(150))
    phone = Column(String(30))
    address = Column(String(250))

    customers = relationship("Customer", back_populates="company")


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    tin = Column(String(50))
    phone = Column(String(30))
    email = Column(String(150))
    company_id = Column(Integer, ForeignKey("companies.id"))

    company = relationship("Company", back_populates="customers")

from sqlalchemy import Float, DateTime
from datetime import datetime


class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, index=True)
    invoice_number = Column(String(100), unique=True, nullable=False)
    company_id = Column(Integer, ForeignKey("companies.id"))
    customer_id = Column(Integer, ForeignKey("customers.id"))
    subtotal = Column(Float, nullable=False)
    vat_rate = Column(Float, default=15.0)
    vat_amount = Column(Float, nullable=False)
    total_amount = Column(Float, nullable=False)
    status = Column(String(30), default="draft")
    created_at = Column(DateTime, default=datetime.utcnow)
