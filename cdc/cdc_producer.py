import json
import time
import random
from kafka import KafkaProducer


def generate_change():
    # simulate CDC change event for a user table
    op = random.choice(['insert', 'update', 'delete'])
    user_id = random.randint(1, 20)
    payload = {
        'op': op,
        'id': user_id,
        'age': random.randint(18, 80),
        'score': round(random.uniform(0, 1), 3)
    }
    return payload


def run_cdc_producer(brokers='localhost:9092', topic='db_changes', interval=1.0):
    producer = KafkaProducer(bootstrap_servers=brokers, value_serializer=lambda v: json.dumps(v).encode('utf-8'))
    try:
        while True:
            ev = generate_change()
            producer.send(topic, ev)
            print('cdc sent', ev)
            time.sleep(interval)
    except KeyboardInterrupt:
        print('stopping')
    finally:
        producer.flush()
        producer.close()


if __name__ == '__main__':
    run_cdc_producer()
