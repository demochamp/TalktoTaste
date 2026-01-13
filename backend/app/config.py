from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

# Read environment variables
MONGO_URL = os.getenv("MONGO_URL")
DB_NAME = os.getenv("DB_NAME")

# Create MongoDB client
client = AsyncIOMotorClient(MONGO_URL)

# Select database
database = client[DB_NAME]
