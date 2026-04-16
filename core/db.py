from mongoengine import connect
import os

def connect_db():
    connect(
        db=os.getenv("MONGO_DB_NAME"),
        host=os.getenv("MONGO_URI")
    )
    print("MongoDB connected successfully.")
