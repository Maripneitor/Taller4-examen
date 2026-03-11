from pydantic import BaseModel
from typing import Optional

class Ticket(BaseModel):
    id: Optional[int] = None
    folio: str
    total: float
    caja: str

class Invoice(BaseModel):
    id: Optional[int] = None
    ticket_folio: str
    total: float
    caja: str
    status: str = "SIMPLIFIED"
