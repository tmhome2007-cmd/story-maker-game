from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from db import load_turns, save_turn
from model import narrate

app = FastAPI()


class Action(BaseModel):
    text: str


@app.get("/")
def home():
    return FileResponse("static/index.html")


@app.get("/turns")
def turns():
    return load_turns()


@app.post("/turn")
def turn(action: Action):
    narration = narrate(load_turns(), action.text)
    save_turn(action.text, narration)
    return {"narration": narration}
