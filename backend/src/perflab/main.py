from fastapi import FastAPI

from perflab.core.config import get_settings
from perflab.core.logging import configure_logging


def create_app() -> FastAPI:
    configure_logging()
    settings = get_settings()

    return FastAPI(
        title=settings.app_name,
        debug=settings.environment == "local",
    )


app = create_app()
