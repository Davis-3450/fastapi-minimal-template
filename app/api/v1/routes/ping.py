from .router import v1_router


@v1_router.api_route("/ping", tags=["ping"])
async def ping():
    return {"message": "pong"}
