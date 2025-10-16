import time
from pyspark.sql import SparkSession


def run_in_memory_demo(parquet_path: str):
    spark = SparkSession.builder.appName('in_memory_demo').getOrCreate()
    df = spark.read.parquet(parquet_path)

    # baseline: compute mean without cache
    start = time.time()
    mean1 = df.groupBy().avg().collect()
    t1 = time.time() - start

    # cache and repeat
    df.cache()
    start = time.time()
    mean2 = df.groupBy().avg().collect()
    t2 = time.time() - start

    print('time no-cache:', t1)
    print('time with-cache:', t2)
    spark.stop()


if __name__ == '__main__':
    import sys
    if len(sys.argv) < 2:
        print('Usage: in_memory_demo.py <parquet_path>')
    else:
        run_in_memory_demo(sys.argv[1])
