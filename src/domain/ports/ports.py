from abc import ABC, abstractmethod
from src.domain.models.models import Ticket

class TicketRepository(ABC):
    @abstractmethod
    def save(self, ticket: Ticket) -> Ticket:
        pass

    @abstractmethod
    def get_all(self) -> list[Ticket]:
        pass

class MessagingPort(ABC):
    @abstractmethod
    def send_ticket_created(self, ticket: Ticket):
        pass
