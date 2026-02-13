from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    app_name: str = Field(default="Blockchain Demo", alias="APP_NAME")
    app_env: str = Field(default="dev", alias="APP_ENV")

    mongodb_uri: str = Field(default="", alias="MONGODB_URI")
    mongodb_db: str = Field(default="blockchain_demo", alias="MONGODB_DB")

    # Collections
    access_collection: str = Field(default="access", alias="MONGODB_ACCESS_COLLECTION")
    transactions_collection: str = Field(default="transactions", alias="MONGODB_TRANSACTIONS_COLLECTION")
    blocks_collection: str = Field(default="blocks", alias="MONGODB_BLOCKS_COLLECTION")

    # Hash
    hash_algorithm: str = Field(default="sha256", alias="HASH_ALGORITHM")

    # API
    cors_origins: str = Field(default="http://localhost:5173", alias="CORS_ORIGINS")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
