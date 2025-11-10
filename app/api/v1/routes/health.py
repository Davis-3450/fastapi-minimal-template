from routes import v1_router


@v1_router.api_route("/health", tags=["health"])
async def health():
    return {"message": "ok"}
