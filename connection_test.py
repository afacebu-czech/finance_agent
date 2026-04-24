import time
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError
import subprocess

def test_db_connection(max_retries=5, wait_time=10):
    db_url = "postgresql+psycopg://ai:ai@localhost:5532/ai"
    
    for attempt in range(max_retries):
        try:
            print(f"[INFO] Connection attempt {attempt + 1}/{max_retries}")
            engine = create_engine(db_url)
            with engine.connect() as connection:
                result = connection.execute(text("SELECT version();"))
                version = result.fetchone()[0]
                print("[INFO] Successfully connected to PostgreSQL!")
                print(f"[INFO] Server version: {version}")
                
                # Test vector extension
                connection.execute(text("CREATE EXTENSION IF NOT EXISTS vector;"))
                print("[INFO] Vector extension ready!")
                return engine
        except OperationalError as e:
            print(f"[ERROR] Attempt {attempt + 1} failed, waiting {wait_time} seconds...")
            print("[INFO] Checking postgres status:")
            print(subprocess.run("ps aux | grep postgres", shell=True, capture_output=True, text=True).stdout)
            print("[INFO] Latest logs:")
            print(subprocess.run("tail -n 20 postgres.log", shell=True, capture_output=True, text=True).stdout)
            time.sleep(wait_time)
            
    return None

# 30 secs sleep time for DB to finish set up before testing for connection
print("[INFO] Waiting for database to initialize...")
time.sleep(30)

engine = test_db_connection()

if engine:
    print("[SUCCESS] Database is ready for RAG Agent initialization!")
else:
    print("[ERROR] Database connection failed. Please check the logs above.")