from fastapi import FastAPI, Depends
from src.application.use_cases.ticket_use_cases import CreateTicketUseCase, ListTicketsUseCase
from src.infrastructure.adapters.persistence.mysql_repository import MySQLTicketRepository
from src.infrastructure.adapters.messaging.rabbitmq_producer import RabbitMQProducer
from src.domain.models.models import Ticket
import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.getcwd(), ".config", ".env"))

app = FastAPI(title="Ticket Management API")

DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_URL = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"
RABBITMQ_HOST = os.getenv("RABBITMQ_HOST")
QUEUE_NAME = os.getenv("QUEUE_NAME")

repository = MySQLTicketRepository(DB_URL)
producer = RabbitMQProducer(RABBITMQ_HOST, QUEUE_NAME)

create_ticket_use_case = CreateTicketUseCase(repository, producer)
list_tickets_use_case = ListTicketsUseCase(repository)

@app.post("/ventas/", response_model=Ticket)
def create_ticket(ticket: Ticket):
    return create_ticket_use_case.execute(ticket.folio, ticket.total, ticket.caja)

@app.get("/ventas/", response_model=list[Ticket])
def list_tickets():
    return list_tickets_use_case.execute()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
