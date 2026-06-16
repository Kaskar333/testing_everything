import pika

connection = pika.BlockingConnection(
    pika.ConnectionParameters('127.0.0.1', port=5672)
)

channel = connection.channel()

# create queue
channel.queue_declare(queue='test_queue')

for i in range(10):
    channel.basic_publish(
        exchange='',
        routing_key='test_queue',
        body='Hello from Python Producer 🚀'
    )

print("Message sent!")

connection.close()