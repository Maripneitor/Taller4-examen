import pika
import json
from src.domain.models.models import Ticket
from src.domain.ports.ports import MessagingPort

class RabbitMQProducer(MessagingPort):
    def __init__(self, host: str, queue: str):
        self.host = host
        self.queue = queue

    def send_ticket_created(self, ticket: Ticket):
        connection = pika.BlockingConnection(pika.ConnectionParameters(host=self.host))
        channel = connection.channel()
        channel.queue_declare(queue=self.queue)

        message = ticket.dict()
        channel.basic_publish(exchange='', routing_key=self.queue, body=json.dumps(message))
        print(f" [x] Sent ticket: {message}")
        connection.close()
