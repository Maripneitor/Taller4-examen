from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from src.domain.models.models import Ticket
from src.domain.ports.ports import TicketRepository

Base = declarative_base()

class TicketDB(Base):
    __tablename__ = "tickets"
    id = Column(Integer, primary_key=True, index=True)
    folio = Column(String(50), unique=True)
    total = Column(Float)
    caja = Column(String(50))

class MySQLTicketRepository(TicketRepository):
    def __init__(self, db_url: str):
        self.engine = create_engine(db_url)
        Base.metadata.create_all(self.engine)
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)

    def save(self, ticket: Ticket) -> Ticket:
        db = self.SessionLocal()
        db_ticket = TicketDB(folio=ticket.folio, total=ticket.total, caja=ticket.caja)
        db.add(db_ticket)
        db.commit()
        db.refresh(db_ticket)
        ticket.id = db_ticket.id
        db.close()
        return ticket

    def get_all(self) -> list[Ticket]:
        db = self.SessionLocal()
        db_tickets = db.query(TicketDB).all()
        tickets = [Ticket(id=t.id, folio=t.folio, total=t.total, caja=t.caja) for t in db_tickets]
        db.close()
        return tickets
