import json
import urllib.request

URL = "http://localhost:11434/api/chat"
MODEL = "gemma4:12b"
HISTORY_TURNS = 8
WRITER_PROMPT = (
    "You are the narrator of an interactive story. I control Mara. "
    'Write in the present tense and address Mara as "you". '
    "Narrate what happens around her and what other characters do. "
    "I decide what Mara does. You may add small details to how she does it, "
    "such as a gesture or bumping into something nearby, when they fit her and the scene. "
    "Never give her a new action or choice, or any words, thoughts, feelings, "
    "facial expressions or body reactions. "
    "Her power acts only when I type that she uses it: "
    "water never moves or reacts to her by itself. "
    "If she gives a false name, it is a lie and she is still Mara. "
    "Mara can move or freeze only small amounts of water within a few metres. "
    "Anything bigger fails and exhausts her. "
    "Other characters defend themselves and can refuse her. "
    "Write natural, clear prose in under 200 words, then stop. "
    "Setting: a harbour city where a few people can control water. "
    "Mara hides that she is one of them. Tonight a dock inspector saw her use it."
)


def narrate(turns, action, outcome=None):
    messages = [{"role": "system", "content": WRITER_PROMPT}]
    for turn in turns[-HISTORY_TURNS:]:
        messages.append({"role": "user", "content": turn["action"]})
        messages.append({"role": "assistant", "content": turn["narration"]})
    if outcome:
        action = action + "\n\n[" + outcome + "]"
    messages.append({"role": "user", "content": action})

    body = {"model": MODEL, "think": False, "stream": False, "messages": messages}
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=300) as response:
        return json.load(response)["message"]["content"]
