from src.domain.models.models import Ticket
from src.domain.ports.ports import TicketRepository, MessagingPort

class CreateTicketUseCase:
    def __init__(self, ticket_repository: TicketRepository, messaging_port: MessagingPort):
        self.ticket_repository = ticket_repository
        self.messaging_port = messaging_port

    def execute(self, folio: str, total: float, caja: str) -> Ticket:
        ticket = Ticket(folio=folio, total=total, caja=caja)
        saved_ticket = self.ticket_repository.save(ticket)
        self.messaging_port.send_ticket_created(saved_ticket)
        return saved_ticket

class ListTicketsUseCase:
    def __init__(self, ticket_repository: TicketRepository):
        self.ticket_repository = ticket_repository

    def execute(self) -> list[Ticket]:
        return self.ticket_repository.get_all()
