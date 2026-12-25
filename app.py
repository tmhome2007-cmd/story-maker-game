from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from model import narrate

app = FastAPI()


class Action(BaseModel):
    text: str


@app.get("/")
def home():
    return FileResponse("static/index.html")


@app.post("/turn")
def turn(action: Action):
    return {"narration": narrate(action.text)}
