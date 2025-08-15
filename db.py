# db.py
import ssl
from motor.motor_asyncio import AsyncIOMotorClient
from config import MONGO_URI, DB_NAME

client = None
db = None

async def connect_to_mongo():
    """
    Initialize MongoDB (Motor) client and test connectivity.
    Forces TLS verification to avoid SSL handshake issues on Heroku.
    """
    global client, db
    try:
        client = AsyncIOMotorClient(
            MONGO_URI,
            serverSelectionTimeoutMS=5000,   # fail fast if not reachable
            tls=True,
            tlsAllowInvalidCertificates=False,
            tlsCAFile=ssl.get_default_verify_paths().cafile,
        )
        db = client[DB_NAME]
        # Test connection
        await db.command("ping")
        print("✅ Connected to MongoDB Atlas (Motor)")
    except Exception as e:
        print(f"❌ MongoDB connection error: {e}")
        raise

def get_database():
    """Return the Motor database instance; must be initialized in startup."""
    if db is None:
        raise RuntimeError("MongoDB is not initialized yet. Ensure connect_to_mongo() ran in startup.")
    return db

async def close_mongo_connection():
    """Close the MongoDB connection."""
    global client
    if client:
        client.close()
        print("🔌 MongoDB connection closed")
