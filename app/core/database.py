import boto3
import os
from dotenv import load_dotenv

load_dotenv()

def get_dynamodb():
    """Return a DynamoDB resource. Uses local endpoint in dev if set."""
    kwargs = {
        "region_name": os.getenv("AWS_REGION", "us-east-1"),
    }
    endpoint = os.getenv("DYNAMODB_ENDPOINT")  # e.g. http://localhost:8000 for local dev
    if endpoint:
        kwargs["endpoint_url"] = endpoint

    return boto3.resource("dynamodb", **kwargs)

def get_table(table_name: str):
    db = get_dynamodb()
    return db.Table(table_name)

QUOTES_TABLE = os.getenv("DYNAMODB_TABLE_QUOTES", "devquote-quotes")
USERS_TABLE = os.getenv("DYNAMODB_TABLE_USERS", "devquote-users")
