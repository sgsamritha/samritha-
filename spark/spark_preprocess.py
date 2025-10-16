from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, hour
from pyspark.sql.types import DoubleType


def spark_preprocess(input_path: str, output_path: str):
    spark = SparkSession.builder.appName('preprocess').getOrCreate()
    df = spark.read.option('header', True).csv(input_path)

    # drop duplicates
    df = df.dropDuplicates()

    # cast numeric columns where possible (best-effort)
    for c in df.columns:
        df = df.withColumn(c, when(col(c).rlike('^-?\\d+(\\.\\d+)?$'), col(c).cast(DoubleType())).otherwise(col(c)))

    # fill numeric nulls with median - Spark has no direct median; use approxQuantile
    numeric_cols = [f.name for f in df.schema.fields if isinstance(f.dataType, DoubleType)]
    for c in numeric_cols:
        quantiles = df.approxQuantile(c, [0.5], 0.01)
        if quantiles:
            median = quantiles[0]
            df = df.na.fill({c: median})

    # feature engineering: timestamp -> hour
    if 'timestamp' in df.columns:
        try:
            df = df.withColumn('hour_of_day', hour(col('timestamp')))
        except Exception:
            pass

    # write processed
    df.write.mode('overwrite').parquet(output_path)
    spark.stop()


if __name__ == '__main__':
    import sys
    if len(sys.argv) < 3:
        print('Usage: spark_preprocess.py <input_csv> <output_parquet>')
    else:
        spark_preprocess(sys.argv[1], sys.argv[2])
