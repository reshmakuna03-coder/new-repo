
import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

mongo_uri = os.getenv("MONGODB_URI")

client = MongoClient(mongo_uri)

dB = client.get_database("test_db")
mongo_collection =  dB.get_collection("test_collection")
