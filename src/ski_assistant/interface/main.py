from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from ski_assistant.config import settings
from ski_assistant.interface.api.v1 import chat, routes


def create_app() -> FastAPI:
    app = FastAPI(
        title="Ski Alpinism Assistant",
        version="0.1.0",
        debug=settings.debug,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(chat.router, prefix="/v1")
    app.include_router(routes.router, prefix="/v1")

    @app.get("/health")
    async def health() -> dict:
        return {"status": "ok"}

    return app


app = create_app()
