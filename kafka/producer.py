import json
import time
import random
from kafka import KafkaProducer


def generate_sensor_event():
    return {
        'sensor_id': random.randint(1, 5),
        'timestamp': int(time.time() * 1000),
        'value': round(random.uniform(10, 100), 2)
    }


def run_producer(brokers='localhost:9092', topic='sensors', interval=1.0):
    producer = KafkaProducer(bootstrap_servers=brokers, value_serializer=lambda v: json.dumps(v).encode('utf-8'))
    try:
        while True:
            ev = generate_sensor_event()
            producer.send(topic, ev)
            print('sent', ev)
            time.sleep(interval)
    except KeyboardInterrupt:
        print('stopping producer')
    finally:
        producer.flush()
        producer.close()


if __name__ == '__main__':
    run_producer()
