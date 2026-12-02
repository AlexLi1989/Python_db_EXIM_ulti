import csv

import psycopg2
from psycopg2.extras import execute_values

from config import TABLES, TARGET_DB


def db_import(config, csv_path, table_name, id_column=None):
    with open(csv_path, newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        headers = next(reader)
        rows = [[value or None for value in row] for row in reader]

    if not rows:
        return

    columns = ", ".join(headers)
    query = f"""
        INSERT INTO {table_name} ({columns})
        OVERRIDING SYSTEM VALUE VALUES %s
        ON CONFLICT DO NOTHING
    """

    with psycopg2.connect(**config) as conn, conn.cursor() as cur:
        execute_values(cur, query, rows, page_size=1000)
        if id_column:
            cur.execute(f"""
                SELECT setval(
                    pg_get_serial_sequence('{table_name}', '{id_column}'),
                    COALESCE((SELECT MAX({id_column}) FROM {table_name}), 0) + 1,
                    false
                )
            """)


if __name__ == "__main__":
    print("Import starts")
    for table_name, id_column in TABLES:
        csv_path = f"exports/{table_name}.csv"
        db_import(TARGET_DB, csv_path, table_name, id_column)
    print("Import done")
