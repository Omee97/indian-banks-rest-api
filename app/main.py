from fastapi import FastAPI
from .endpoints import router

app = FastAPI(title="Indian Banks REST API")

app.include_router(router)
