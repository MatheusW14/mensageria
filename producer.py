import pika
import json
import time

connection = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
channel = connection.channel()
channel.queue_declare(queue="tarefas", durable=True)

TOTAL = 30

for i in range(1, TOTAL + 1):
    tarefa = {"id": i, "descricao": f"Tarefa {i}"}
    channel.basic_publish(
        exchange="",
        routing_key="tarefas",
        body=json.dumps(tarefa),
        properties=pika.BasicProperties(delivery_mode=2),  # mensagem persistente
    )
    print(f"[ENVIADA] {tarefa}")
    time.sleep(0.1)

print(f"Total de mensagens enviadas: {TOTAL}")
connection.close()
