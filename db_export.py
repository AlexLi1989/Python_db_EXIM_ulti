import csv
import os

import psycopg2

from config import SOURCE_DB, TABLES


def db_export(config, query, csv_path):
    with psycopg2.connect(**config) as conn, conn.cursor() as cur:
        cur.execute(query)
        headers = [desc[0] for desc in cur.description]

        os.makedirs(os.path.dirname(csv_path) or ".", exist_ok=True)
        with open(csv_path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow(headers)
            writer.writerows(
                [value.strip() if isinstance(value, str) else value for value in row]
                for row in cur
            )


if __name__ == "__main__":
    print("Export starts")
    for table_name, _ in TABLES:
        csv_path = f"exports/{table_name}.csv"
        query = f"SELECT * FROM {table_name};"
        db_export(SOURCE_DB, query, csv_path)
    print("Export done")
