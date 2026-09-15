from fastapi import FastAPI

from app.api.routes import router

import utils.transport
import utils.session
app = FastAPI()
app.include_router(router)


@app.get("/")
async def root():
    return {"message": "Hello World"}
