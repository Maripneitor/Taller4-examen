from src.infrastructure.adapters.messaging.rabbitmq_consumer import start_consumer

if __name__ == "__main__":
    print("Starting RabbitMQ Consumer (Secondary Tasks)...")
    start_consumer(host='localhost', queue='ticket_events')
