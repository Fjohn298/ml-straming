# spark_streaming.py
from pyspark.sql import SparkSession
from pyspark.streaming import StreamingContext
from pyspark.streaming.kafka import KafkaUtils

spark = SparkSession.builder.appName("TwitterSentiment").getOrCreate()
ssc = StreamingContext(spark.sparkContext, 5)

kafkaStream = KafkaUtils.createStream(ssc, "zookeeper:2181", "spark-streaming", {"twitter-topic":1})

def process_rdd(rdd):
    if not rdd.isEmpty():
        df = spark.read.json(rdd)
        # Limpieza básica
        df.show()

kafkaStream.foreachRDD(process_rdd)
ssc.start()
