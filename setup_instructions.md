Windows PowerShell quickstart (local Kafka & Spark)

1. Install dependencies (recommended in a virtualenv):

python -m venv .venv; .\.venv\Scripts\Activate.ps1; python -m pip install -r requirements.txt

2. Start Kafka (if installed locally) or use Docker Compose. Example docker-compose is not included; use your own local setup.

3. Create Kafka topics:

# PowerShell commands
kafka-topics.bat --create --bootstrap-server localhost:9092 --replication-factor 1 --partitions 1 --topic sensors
kafka-topics.bat --create --bootstrap-server localhost:9092 --replication-factor 1 --partitions 1 --topic db_changes

4. Run producer and consumer (each in its own terminal):

python .\kafka\producer.py
python .\kafka\consumer.py

5. Run PySpark jobs via spark-submit:

spark-submit .\spark\spark_preprocess.py input.csv output_parquet
spark-submit .\spark\in_memory_demo.py output_parquet

6. Run CDC demo:

python .\cdc\cdc_producer.py
python .\cdc\cdc_consumer_incremental.py

7. Run tests:

pytest -q
