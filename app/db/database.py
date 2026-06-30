import psycopg2
import os

DATABASE_URL = os.getenv("DATABASE_URL")
def get_connection():
    try:
        conn = psycopg2.connect(DATABASE_URL)
        return conn
    except Exception as e:
        print(f"Error connecting to the database: {e}")
        return None