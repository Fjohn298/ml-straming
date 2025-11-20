# main.tf
provider "aws" {
  region = "us-east-1"
}

resource "aws_emr_cluster" "spark_cluster" {
  name          = "spark-streaming-cluster"
  release_label = "emr-6.3.0"
  applications  = ["Spark"]
  instance_type = "m5.xlarge"
  instance_count = 3
}