from pymongo import MongoClient
import pprint

def run_mongo_shell():
    try:
        # Connect to MongoDB
        client = MongoClient("mongodb://localhost:27017/")
        
        print("Connected to MongoDB!")
        print("Default Database: 'student_db'")
        print("Default Collection: 'students'")
        print("-" * 50)
        print("You are now in a Python-Mongo Shell.")
        print("Available variables: 'db' (database), 'col' (collection)")
        print("Examples:")
        print("  col.find_one()")
        print("  col.insert_one({'name': 'Sara', 'age': 20})")
        print("  col.delete_many({'name': 'Sara'})")
        print("-" * 50)
        
        db = client["student_db"]
        col = db["students"]

        while True:
            try:
                # Get input from user (Python code)
                command = input("Mongo-Py > ").strip()
                
                if command.lower() in ['exit', 'quit']:
                    break
                    
                if not command:
                    continue

                # Execute the input as Python code
                # We use eval() for expressions that return values, and exec() for statements
                try:
                    result = eval(command)
                    if result is not None:
                        if hasattr(result, 'rewind'): # Check if it's a cursor (like from .find())
                            for doc in result:
                                pprint.pprint(doc)
                        else:
                            pprint.pprint(result)
                except SyntaxError:
                    # If eval fails (e.g. valid statements like assignment), try exec
                    exec(command)
                    print("Executed.")

            except Exception as e:
                print(f"Error: {e}")

        client.close()
        print("MongoDB connection closed.")

    except Exception as e:
        print("Connection Error:", e)

if __name__ == "__main__":
    run_mongo_shell()