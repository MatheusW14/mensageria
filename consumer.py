import pika
import json
import time

processadas = 0


def callback(ch, method, properties, body):
    global processadas
    tarefa = json.loads(body)
    print(f"[PROCESSANDO] {tarefa}")
    time.sleep(1)  # simula trabalho
    ch.basic_ack(delivery_tag=method.delivery_tag)
    processadas += 1
    print(f"[CONCLUÍDA] {tarefa['id']} | Total processadas: {processadas}")


connection = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
channel = connection.channel()
channel.queue_declare(queue="tarefas", durable=True)
channel.basic_qos(prefetch_count=1)
channel.basic_consume(queue="tarefas", on_message_callback=callback)

print("Aguardando mensagens. CTRL+C para sair.")
try:
    channel.start_consuming()
except KeyboardInterrupt:
    print(f"\nConsumidor interrompido. Total processadas nesta execução: {processadas}")
    channel.stop_consuming()
    connection.close()
