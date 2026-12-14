"""Récupère le Parquet Bronze du TP 1 (MinIO du TP 1 démarré, port 9000)."""
import os
import boto3
import pyarrow.parquet as pq

s3 = boto3.client("s3", endpoint_url="http://localhost:9000",
                  aws_access_key_id="minioadmin",
                  aws_secret_access_key="minioadmin")

os.makedirs("notebooks/data/orders", exist_ok=True)
for obj in s3.list_objects_v2(Bucket="bronze", Prefix="parquet/orders/")["Contents"]:
    dest = "notebooks/data/orders/" + os.path.basename(obj["Key"])
    s3.download_file("bronze", obj["Key"], dest)
    # Conversion nanosecondes -> microsecondes, lisible par Spark
    table = pq.read_table(dest)
    pq.write_table(table, dest, coerce_timestamps="us", allow_truncated_timestamps=True)
    print("téléchargé :", dest)