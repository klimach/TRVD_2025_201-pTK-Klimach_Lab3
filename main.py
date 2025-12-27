from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from database.database import engine, Base
import os
import web_ssr.pages_router

app = FastAPI(title="Social network 'Friendline'")

Base.metadata.create_all(bind=engine)

os.makedirs("static/uploads", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(web_ssr.pages_router.router)

