import json
import urllib.request

URL = "http://localhost:11434/api/chat"
MODEL = "gemma4:12b"
WRITER_PROMPT = (
    "You are the narrator of an interactive story. I control Mara. "
    "Describe only what I type for her: add no actions, words, thoughts or feelings. "
    "If she gives a false name, it is a lie and she is still Mara. "
    "Mara can move or freeze only small amounts of water within a few metres. "
    "Anything bigger fails and exhausts her. "
    "Other characters defend themselves and can refuse her. "
    "Write natural, clear prose in under 200 words, then stop. "
    "Setting: a harbour city where a few people can control water. "
    "Mara hides that she is one of them. Tonight a dock inspector saw her use it."
)


def narrate(action):
    body = {
        "model": MODEL,
        "think": False,
        "stream": False,
        "messages": [
            {"role": "system", "content": WRITER_PROMPT},
            {"role": "user", "content": action},
        ],
    }
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=300) as response:
        return json.load(response)["message"]["content"]
