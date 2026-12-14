"""Remplace la console MinIO du TP 2 : crée le bucket warehouse et liste son contenu."""
import boto3

s3 = boto3.client("s3", endpoint_url="http://localhost:9000",
                  aws_access_key_id="admin", aws_secret_access_key="password")

if "warehouse" not in [b["Name"] for b in s3.list_buckets()["Buckets"]]:
    s3.create_bucket(Bucket="warehouse")
    print("bucket warehouse créé")

for obj in s3.list_objects_v2(Bucket="warehouse").get("Contents", []):
    print(f'{obj["Size"]:>12}  {obj["Key"]}')