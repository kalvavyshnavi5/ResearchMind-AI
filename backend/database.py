
import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")

if not MONGODB_URI:
    raise ValueError("MongoDB URI is missing in .env")

client = MongoClient(
    MONGODB_URI,
    serverSelectionTimeoutMS=5000
)

database = client["ResearchMindDB"]

research_collection = database["research_reports"]

def test_connection():
    client.admin.command("ping")
    print("MongoDB Connected Successfully!")
