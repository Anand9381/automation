import mysql.connector
import os
import sys
import time
from mysql.connector import Error

def run_sql_shell():
    print("CI Test")
    print("Starting App...")
    
    # Defaults
    db_host = os.getenv('DB_HOST', 'localhost')
    db_port = int(os.getenv('DB_PORT', '3306'))
    
    print(f"Connecting to MySQL at {db_host}:{db_port}...")

    conn = None
    # Attempt to connect to MySQL with retries
        # This is important because the MySQL container might take a few seconds to initialize
    for i in range(30): # Try for 60 seconds
        try:
            conn = mysql.connector.connect(
                host=db_host,
                port=db_port,
                user="root",
                password="root123",  
                database="student_db"
            )
            if conn.is_connected():
                print("Connected to MySQL successfully!")
                break
        except Error as e:
            print(f"Waiting for MySQL... ({e})")
            time.sleep(2)
    
    if not conn or not conn.is_connected():
        print("Could not connect to MySQL. Exiting.")
        return

    # Check for interactive TTY
    if sys.stdin.isatty():
        print("-" * 40)
        print("INTERACTIVE SQL SHELL")
        print("Type 'exit' to quit.")
        print("-" * 40)

        cursor = conn.cursor()
        while True:
            try:
                query = input("SQL > ").strip()
                if query.lower() in ('exit', 'quit'):
                    break
                if not query:
                    continue
                
                cursor.execute(query)
                
                if query.lower().startswith("select") or query.lower().startswith("show"):
                    results = cursor.fetchall()
                    if results:
                        # Headers
                        print([i[0] for i in cursor.description])
                        for row in results:
                            print(row)
                    else:
                        print("Empty result set.")
                else:
                    conn.commit()
                    print(f"Query executed! Rows affected: {cursor.rowcount}")

            except (EOFError, KeyboardInterrupt):
                print("\nExiting shell.")
                break
            except Error as e:
                print(f"SQL Error: {e}")
            except Exception as e:
                print(f"Error: {e}")
                
        if conn.is_connected():
            cursor.close()
            conn.close()
            print("Connection closed.")
    else:
        print("Running in non-interactive mode. Container is alive.")
        # Keep the container running so you can exec into it
        while True:
            time.sleep(3600)

if __name__ == "__main__":
    run_sql_shell()