import sqlite3
import os

# make the database path absolute based on this package's location so that
# the file is always created in the project directory, regardless of the
# current working directory when the code runs (streamlit changes cwd at
# various times which previously led to multiple database files).
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
DB_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(DB_DIR, "intelligence.db")

def get_connection():
    os.makedirs("data", exist_ok=True)
    return sqlite3.connect(DB_PATH)