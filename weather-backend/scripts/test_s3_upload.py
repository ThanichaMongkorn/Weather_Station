import boto3
import os
from dotenv import load_dotenv

# โหลดค่า .env
load_dotenv()

AWS_REGION = os.getenv("AWS_REGION")
S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME")

print("AWS_REGION =", AWS_REGION)
print("S3_BUCKET_NAME =", S3_BUCKET_NAME)

s3 = boto3.client(
    "s3",
    region_name=AWS_REGION
)

s3.put_object(
    Bucket=S3_BUCKET_NAME,
    Key="test/hello.txt",
    Body="S3 works!"
)

print("✅ Upload success")
