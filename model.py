import json
import urllib.request
from pathlib import Path

URL = "http://localhost:11434/api/chat"
MODEL = "gemma4:12b"
HISTORY_TURNS = 8
NUM_CTX = 16384  # Room for the prompt and the answer, in tokens.
FOLDER = Path(__file__).parent
RULES_FILE = FOLDER / "rules" / "writer.md"
WORLD_FILE = FOLDER / "worlds" / "harbour.json"


def build_prompt():
    world = json.loads(WORLD_FILE.read_text(encoding="utf-8"))
    rules = RULES_FILE.read_text(encoding="utf-8")
    rules = rules.replace("{name}", world["player_character"])
    return (
        f"{rules}\n"
        f"Setting: {world['setting']}\n"
        f"Power: {world['power']}\n"
        f"Situation: {world['situation']}"
    )


def narrate(turns, action, outcome=None):
    messages = [{"role": "system", "content": build_prompt()}]
    for turn in turns[-HISTORY_TURNS:]:
        messages.append({"role": "user", "content": turn["action"]})
        messages.append({"role": "assistant", "content": turn["narration"]})
    if outcome:
        action = action + "\n\n[" + outcome + "]"
    messages.append({"role": "user", "content": action})

    body = {
        "model": MODEL,
        "think": False,
        "stream": False,
        "messages": messages,
        "options": {"num_ctx": NUM_CTX},
    }
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=300) as response:
        data = json.load(response)
    print(f"Prompt: {data.get('prompt_eval_count', '?')} of {NUM_CTX} tokens")
    return data["message"]["content"]
