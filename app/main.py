from fastapi import FastAPI
from app.api.v1.api_router import api_router
from app.db.session import engine
from app.db.base import Base
app = FastAPI()
app.include_router(api_router)

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
