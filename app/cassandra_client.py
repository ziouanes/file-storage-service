from cassandra.cluster import Cluster
from cassandra.auth import PlainTextAuthProvider
import time
import os
from uuid import uuid4
from datetime import datetime

KEYSPACE = "filestorage"
TABLE = "files"

def connect_with_retry(max_attempts=5, delay_seconds=5):
    cluster = None
    for attempt in range(max_attempts):
        try:
            cluster = Cluster([os.getenv('CASSANDRA_HOST', 'cassandra')])
            session = cluster.connect()
            print(f"Successfully connected to Cassandra on attempt {attempt + 1}")

            # Auto-create keyspace if not exists
            session.execute(f"""
                CREATE KEYSPACE IF NOT EXISTS {KEYSPACE}
                WITH replication = {{'class': 'SimpleStrategy', 'replication_factor': 1}}
            """)

            session.set_keyspace(KEYSPACE)

            # Auto-create table if not exists
            session.execute(f"""
                CREATE TABLE IF NOT EXISTS {TABLE} (
                    file_id UUID PRIMARY KEY,
                    filename TEXT,
                    url TEXT,
                    description TEXT,
                    uploader_id TEXT,
                    upload_date TIMESTAMP
                )
            """)
            return session
        except Exception as e:
            if attempt == max_attempts - 1:
                print("Final connection attempt failed. Error:", e)
                raise
            print(f"Connection attempt {attempt + 1} failed, retrying in {delay_seconds} seconds...")
            time.sleep(delay_seconds)

session = connect_with_retry()

def insert_file_metadata(filename, url, description, uploader_id):
    query = f"""
    INSERT INTO {TABLE} (file_id, filename, url, description, uploader_id, upload_date)
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    session.execute(query, (uuid4(), filename, url, description, uploader_id, datetime.utcnow()))

def get_all_files():
    rows = session.execute(f"SELECT * FROM {TABLE}")
    return [row._asdict() for row in rows]
