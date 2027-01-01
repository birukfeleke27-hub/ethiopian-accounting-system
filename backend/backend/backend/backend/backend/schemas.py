
from pydantic import BaseModel, EmailStr
from typing import Optional


class CompanyCreate(BaseModel):
    name: str
    tin: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None


class CustomerCreate(BaseModel):
    name: str
    tin: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    company_id: int


class SupplierCreate(BaseModel):
    name: str
    tin: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    company_id: int
