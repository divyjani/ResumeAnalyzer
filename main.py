from fastapi import FastAPI
from routes.user_routes import router as userrouter
from routes.task_routes import router as taskrouter
from db.db import engine
from models.models import Base
app = FastAPI()

app.include_router(userrouter, prefix="/users")
app.include_router(taskrouter, prefix="/task")


@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.on_event("startup")
async def startup_event():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)