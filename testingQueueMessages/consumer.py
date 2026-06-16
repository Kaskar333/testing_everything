import pika


connection = pika.BlockingConnection(
    pika.ConnectionParameters('127.0.0.1', port=5672)
)

channel = connection.channel()

channel.queue_declare(queue='test_queue')

def callback(ch, method, properties, body):
    print("Received:", body.decode())

channel.basic_consume(
    queue='test_queue',
    on_message_callback=callback,
    auto_ack=True
)

print("Waiting for messages...")

channel.start_consuming()