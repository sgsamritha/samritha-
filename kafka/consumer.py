import json
import time
from collections import deque, defaultdict
from kafka import KafkaConsumer
from sklearn.linear_model import SGDRegressor
import numpy as np


class StreamingProcessor:
    def __init__(self, window_size=10):
        self.window_size = window_size
        self.windows = defaultdict(lambda: deque(maxlen=window_size))
        self.model = SGDRegressor(max_iter=1000, tol=1e-3)
        self.initialized = False

    def process(self, event):
        sid = event['sensor_id']
        val = float(event['value'])
        self.windows[sid].append(val)
        arr = np.array(self.windows[sid]).reshape(-1, 1)

        # rolling average
        roll_avg = arr.mean()

        # online learning: predict next value using previous window
        if len(arr) > 1:
            X = np.arange(len(arr)).reshape(-1, 1)
            y = arr.ravel()
            if not self.initialized:
                # partial_fit requires classes only for classifiers; for regressor we can do partial_fit with shape
                try:
                    self.model.partial_fit(X, y)
                    self.initialized = True
                except Exception:
                    # fallback to fit
                    self.model.fit(X, y)
                    self.initialized = True
            else:
                self.model.partial_fit(X, y)

            next_x = np.array([[len(arr)]])
            pred = float(self.model.predict(next_x)[0])
        else:
            pred = val

        return {'sensor_id': sid, 'rolling_avg': float(roll_avg), 'prediction': pred}


def run_consumer(brokers='localhost:9092', topic='sensors', group_id='group1'):
    consumer = KafkaConsumer(topic, bootstrap_servers=brokers, value_deserializer=lambda m: json.loads(m.decode('utf-8')), group_id=group_id, auto_offset_reset='earliest')
    proc = StreamingProcessor()
    try:
        for msg in consumer:
            ev = msg.value
            out = proc.process(ev)
            print('processed', out)
    except KeyboardInterrupt:
        print('stopping consumer')
    finally:
        consumer.close()


if __name__ == '__main__':
    run_consumer()
