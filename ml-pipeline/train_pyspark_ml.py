# train_pyspark_ml.py
from pyspark.ml.feature import Tokenizer, HashingTF
from pyspark.ml.classification import LogisticRegression
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SentimentTraining").getOrCreate()
data = spark.read.csv("tweets.csv", header=True)

tokenizer = Tokenizer(inputCol="text", outputCol="words")
hashingTF = HashingTF(inputCol="words", outputCol="features")
lr = LogisticRegression(featuresCol="features", labelCol="label")

pipeline = Pipeline(stages=[tokenizer, hashingTF, lr])
model = pipeline.fit(data)
model.save("s3://bucket/model")
