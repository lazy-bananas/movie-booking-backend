import mysql.connector as db
import os
from dotenv import load_dotenv
from contextlib import contextmanager

load_dotenv()

def get_db_connection():
    try:
        con = db.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME"),
            charset="utf8mb4"
        )
        return con
    except db.Error as e:
        print(f"Database connection failed: {e}")
        return None

@contextmanager
def get_db_cursor(commit=False):
    connection = get_db_connection()
    if connection:
        cursor = connection.cursor()
        try:
            yield cursor
            if commit:
                connection.commit()
        except db.Error as e:
            print(f"Database error: {e}")
            connection.rollback()
        finally:
            cursor.close()
            connection.close()
    else:
        yield None
