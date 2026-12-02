import os

from dotenv import load_dotenv

load_dotenv()

SOURCE_DB = {
    "host": os.getenv("SOURCE_DB_HOST"),
    "database": os.getenv("SOURCE_DB_NAME"),
    "user": os.getenv("SOURCE_DB_USER"),
    "password": os.getenv("SOURCE_DB_PASS"),
    "port": os.getenv("SOURCE_DB_PORT", "5432"),
}

TARGET_DB = {
    "host": os.getenv("TARGET_DB_HOST"),
    "database": os.getenv("TARGET_DB_NAME"),
    "user": os.getenv("TARGET_DB_USER"),
    "password": os.getenv("TARGET_DB_PASS"),
    "port": os.getenv("TARGET_DB_PORT", "5432"),
}

TABLES = [
    ("categories", "category_id"),
    ("inventory", "product_id"),
    ("orders", "order_id"),
    ("order_items", "order_item_id"),
]
