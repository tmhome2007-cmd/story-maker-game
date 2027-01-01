import random

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from db import load_turns, save_turn
from model import narrate

app = FastAPI()


class Action(BaseModel):
    text: str


def decide_outcome(text):
    if not text.lower().startswith("/attack "):
        return None
    roll = random.randint(1, 20)
    success = roll >= 9
    print(f"Attack roll: {roll} -> {'success' if success else 'fail'}")
    if success:
        return (
            "The attack succeeds and affects the target as intended. "
            "If it is within the power's limit, it causes no exhaustion."
        )
    return (
        "The attack fails completely and has no effect on the target. "
        "The target stays steady on their feet, unharmed and free to act."
    )


@app.get("/")
def home():
    return FileResponse("static/index.html")


@app.get("/turns")
def turns():
    return load_turns()


@app.post("/turn")
def turn(action: Action):
    outcome = decide_outcome(action.text)
    narration = narrate(load_turns(), action.text, outcome)
    save_turn(action.text, narration)
    return {"narration": narration}
