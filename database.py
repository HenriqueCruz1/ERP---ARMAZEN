import os
import psycopg

def conectar():
    return psycopg.connect(
        dbname="erp",
        user="postgres",
        password=os.environ.get("DB_PASSWORD"),
        host="localhost"
    )