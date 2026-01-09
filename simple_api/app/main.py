from fastapi import FastAPI
from app.routes import router
from app.database import engine
from app.models import User

app = FastAPI(title="Users API")

# Temporary: auto-create tables
User.metadata.create_all(bind=engine)

app.include_router(router)
