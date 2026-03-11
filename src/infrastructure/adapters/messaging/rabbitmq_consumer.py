import pika
import json
import os
import time

def process_ticket(ch, method, properties, body):
    ticket_data = json.loads(body)
    print(f" [x] Processing ticket for invoice: {ticket_data}")

    folio = ticket_data.get('folio')
    total = ticket_data.get('total')
    caja = ticket_data.get('caja')

    invoice_content = f"--- FACTURA SIMPLIFICADA ---\nFolio Ticket: {folio}\nTotal: ${total}\nCaja: {caja}\nFecha: {time.strftime('%Y-%m-%d %H:%M:%S')}\n----------------------------\n"

    filename = f"invoice_{folio}.txt"
    with open(filename, "w") as f:
        f.write(invoice_content)

    print(f" [v] Invoice created and saved to {filename}")
    ch.basic_ack(delivery_tag=method.delivery_tag)

def start_consumer(host, queue):
    retries = 5
    while retries > 0:
        try:
            connection = pika.BlockingConnection(pika.ConnectionParameters(host=host))
            break
        except Exception as e:
            print(f"Waiting for RabbitMQ... {retries} retries left")
            time.sleep(5)
            retries -= 1
    else:
        print("Could not connect to RabbitMQ")
        return

    channel = connection.channel()
    channel.queue_declare(queue=queue)
    channel.basic_consume(queue=queue, on_message_callback=process_ticket)

    print(' [*] Waiting for messages. To exit press CTRL+C')
    channel.start_consuming()

if __name__ == "__main__":
    start_consumer(host='localhost', queue='ticket_events')
