
import psycopg2
import sys

PSQL_CONN_PARAMS = {
    "dbname": "ecg_analysis",
    "user": "ecg_user",
    "password": "sais",
    "host": "127.0.0.1",
    "port": "5432"
}

def reset_database():
    print("WARNING: This will DELETE ALL DATA from 'ecg_features_annotatable' and 'ecg_segments'.")
    print("   There is no undo.")
    
    try:
        conn = psycopg2.connect(**PSQL_CONN_PARAMS)
        conn.autocommit = True
        cur = conn.cursor()
        
        # Truncate tables
        print("   Truncating 'ecg_features_annotatable'...")
        cur.execute("TRUNCATE TABLE ecg_features_annotatable CASCADE;")
        
        print("   Truncating 'ecg_segments'...")
        cur.execute("TRUNCATE TABLE ecg_segments CASCADE;")
        
        print("[SUCCESS] Database cleared successfully.")
            
    except Exception as e:
        print(f"[ERROR] Error resetting database: {e}")
    finally:
        if 'conn' in locals() and conn:
            conn.close()

if __name__ == "__main__":
    reset_database()
