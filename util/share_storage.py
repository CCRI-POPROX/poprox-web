import hashlib
import os

import boto3
from botocore.exceptions import ClientError

SHARE_IMAGE_BUCKET = os.environ.get("SHARE_IMAGE_BUCKET")

s3 = boto3.client("s3")

def share_image_key(html: str) -> str:
    return f"share/{hashlib.sha256(html.encode()).hexdigest()}.png"

def fetch_png(key: str) -> bytes | None:
    try:
        return s3.get_object(Bucket=SHARE_IMAGE_BUCKET, Key=key)["Body"].read()
    except ClientError as e:
        if e.response["Error"]["Code"] == "NoSuchKey":
            return None
        raise


def store_png(key: str, png: bytes) -> None:
    s3.put_object(Bucket=SHARE_IMAGE_BUCKET, Key=key, Body=png, ContentType="image/png")