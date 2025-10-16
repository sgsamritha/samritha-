from kafka.admin import KafkaAdminClient, NewTopic
import time


def create_topics(brokers='localhost:9092', topics=None):
    if topics is None:
        topics = ['sensors', 'db_changes']
    admin = KafkaAdminClient(bootstrap_servers=brokers, client_id='admin')
    existing = admin.list_topics()
    new_topics = []
    for t in topics:
        if t not in existing:
            new_topics.append(NewTopic(name=t, num_partitions=1, replication_factor=1))
    if new_topics:
        admin.create_topics(new_topics=new_topics)
        print('created topics:', [t.name for t in new_topics])
    else:
        print('topics already exist')
    admin.close()


if __name__ == '__main__':
    # wait a bit for Kafka to be ready when using docker-compose
    time.sleep(5)
    create_topics()
