# Data Processing & Streaming Challenge - Starter Repo

This repository contains starter code and examples for the Data Preprocessing, Real-Time Streaming, Incremental CDC, and In-Memory Processing challenges.

Structure:
- `preprocessing/` - pandas helper and package
- `spark/` - PySpark preprocessing and in-memory demo scripts
- `kafka/` - Kafka producer and consumer (real-time streaming)
- `cdc/` - CDC producer (simulated) and incremental consumer
- `tests/` - pytest unit tests
- `requirements.txt` - Python dependencies

See `setup_instructions.md` for Windows PowerShell quickstart (install, create topics, run services).

What I implemented:
- Pandas-based preprocessing (`preprocessing/pandas_preprocess.py`) covering missing values, type casts, dedup, normalization, and feature engineering.
- PySpark preprocessing (`spark/spark_preprocess.py`) that reads CSV, casts numeric-like columns, fills numeric nulls with median, and writes Parquet.
- Kafka producer/consumer example (`kafka/producer.py`, `kafka/consumer.py`) producing synthetic sensor data and processing it with rolling averages and online SGDRegressor.
- CDC simulator and incremental updater (`cdc/cdc_producer.py`, `cdc/cdc_consumer_incremental.py`) demonstrating batch partial_fit updates.
- In-memory Spark demo (`spark/in_memory_demo.py`) showing caching performance.
- Small pytest (`tests/test_preprocess.py`) for preprocessing helper.

Next steps you might want to take:
- Add Docker Compose for Kafka and Zookeeper to make local testing easier.
- Expand Spark jobs to demonstrate normalization and more feature engineering using DataFrame APIs.
- Add more robust CDC handling (keyed state, deletes) and persistence for model state.

License: MIT

Running locally with Docker (recommended)

1. Start Kafka & Zookeeper with Docker Compose:

PowerShell:

```powershell
docker-compose up -d
```

2. Create topics (use the Kafka container's client or your local Kafka binaries). From PowerShell you can exec into the container:

```powershell
docker exec -it <kafka_container_name> bash
# then inside container:
kafka-topics.sh --create --bootstrap-server localhost:9092 --replication-factor 1 --partitions 1 --topic sensors
kafka-topics.sh --create --bootstrap-server localhost:9092 --replication-factor 1 --partitions 1 --topic db_changes
```

3. Run the example producer and consumer in separate PowerShell windows (after activating the venv):

```powershell
python .\kafka\producer.py
python .\kafka\consumer.py
```

4. Run the CDC demo similarly:

```powershell
python .\cdc\cdc_producer.py
python .\cdc\cdc_consumer_incremental.py
```

5. Test Spark preprocessing locally using `spark-submit` (requires Spark installed or using spark docker images):

```powershell
spark-submit .\spark\spark_preprocess.py .\data\sample_input.csv .\data\processed_parquet
spark-submit .\spark\in_memory_demo.py .\data\processed_parquet
```

If you prefer I can add a Docker-based Spark service and a `docker-compose.override.yml` to include Spark in Docker as well.

Simple easy demo (one terminal setup)

1. Activate virtualenv:

```powershell
.\.venv\Scripts\Activate.ps1
```

2. Install requirements (only needed once):

```powershell
python -m pip install -r requirements.txt
```

3. Start Kafka + Zookeeper with Docker Compose:

```powershell
docker-compose up -d
```

4. Run the provided helper to create topics and start the demo (this will start producer/consumer in background processes and run the preprocessing job):

```powershell
python .\kafka\create_topics.py
Start-Process -NoNewWindow -FilePath python -ArgumentList '.\\kafka\\producer.py'
Start-Process -NoNewWindow -FilePath python -ArgumentList '.\\kafka\\consumer.py'
python .\preprocessing\run_preprocess.py
```

Or run the convenience script included:

```powershell
.\run_all_demo.ps1
```

That runs a minimal end-to-end demo:
- Kafka producer emits sensor events to `sensors` topic
- Kafka consumer processes rolling averages
- Preprocessing runner reads `data/sample_input.csv`, cleans it, and writes `data/processed_output.csv`

Publish to GitHub

I included a helper script `publish_to_github.ps1` to initialize a repo and push to GitHub. It uses `gh` (GitHub CLI) when available, or prints manual instructions if `gh` is not installed.

If `git` and `gh` are installed locally you can run:

```powershell
.\publish_to_github.ps1 -repoName "your-github-repo-name" -visibility public
```

Or do it manually:

```powershell
git init
git add .
git commit -m "Initial commit: Data Processing Starter Repo"
git remote add origin https://github.com/<your-username>/<repo>.git
git branch -M main
git push -u origin main
```

