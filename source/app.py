import os

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

app.mount("/static", StaticFiles(directory="source/static"), name="static")


@app.get("/")
async def index():
    return FileResponse(os.path.join("source", "static", "index.html"))


@app.get("/about")
async def about():
    return FileResponse(os.path.join("source", "static", "about.html"))


@app.get("/learn")
async def learn():
    return FileResponse(os.path.join("source", "static", "learn.html"))


@app.get("/test")
async def test():
    return FileResponse(os.path.join("source", "static", "test.html"))
