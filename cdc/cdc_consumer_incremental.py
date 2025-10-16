import json
from kafka import KafkaConsumer
from sklearn.cluster import MiniBatchKMeans
import numpy as np


class IncrementalModel:
    def __init__(self, n_clusters=3):
        self.model = MiniBatchKMeans(n_clusters=n_clusters, batch_size=10)
        self.data = []

    def apply_change(self, change):
        op = change.get('op')
        if op == 'insert' or op == 'update':
            vec = np.array([change.get('age', 0), change.get('score', 0.0)])
            self.data.append(vec)
            # incremental update
            X = np.array(self.data[-10:])
            try:
                self.model.partial_fit(X)
            except Exception:
                # if not initialized, fit
                self.model.fit(X)
        elif op == 'delete':
            # noop or remove from local store (simple)
            # in a real system we'd maintain keys and remove
            pass

        return {'n_samples': len(self.data)}


def run_cdc_consumer(brokers='localhost:9092', topic='db_changes'):
    consumer = KafkaConsumer(topic, bootstrap_servers=brokers, value_deserializer=lambda m: json.loads(m.decode('utf-8')))
    model = IncrementalModel()
    try:
        for msg in consumer:
            out = model.apply_change(msg.value)
            print('model updated', out)
    except KeyboardInterrupt:
        print('stopping')
    finally:
        consumer.close()


if __name__ == '__main__':
    run_cdc_consumer()
