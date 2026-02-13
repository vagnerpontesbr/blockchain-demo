from pymongo import MongoClient
from app.core.settings import settings

_client = None


def validate_settings() -> None:
    if not settings.mongodb_uri:
        raise RuntimeError("MONGODB_URI is not configured")


def get_client() -> MongoClient:
    global _client
    if _client is None:
        validate_settings()
        _client = MongoClient(settings.mongodb_uri)
    return _client


def get_db():
    return get_client()[settings.mongodb_db]
