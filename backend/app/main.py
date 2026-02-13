import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.settings import settings
from app.db.mongo import validate_settings
from app.api.routes import router as api_router

app = FastAPI(title=settings.app_name)

logger = logging.getLogger("blockchain-demo")

origins = [o.strip() for o in settings.cors_origins.split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api", tags=["api"])


@app.on_event("startup")
def _startup_validation():
    validate_settings()
    logger.info(
        "Startup config | app=%s env=%s db=%s collections=%s,%s,%s",
        settings.app_name,
        settings.app_env,
        settings.mongodb_db,
        settings.access_collection,
        settings.transactions_collection,
        settings.blocks_collection,
    )
