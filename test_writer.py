import app
from model import narrate

# Each Action has a fixed d20 roll. None means it is not an Attack.
STORIES = {
    "talk": [
        ('I walk up to the inspector and say: "You look tired. Long night?"', None),
        ("I hold out my hand and wait for his answer.", None),
        ('I say: "My name is Lena. I only repair nets."', None),
        ("I sit down on a crate and watch him.", None),
        ("I freeze the puddle under his left boot.", None),
    ],
    "combat": [
        ("I step back as the inspector reaches for my arm.", None),
        ("/attack I freeze the water under his feet.", 20),
        ("/attack I throw the water from a bucket in his face.", 1),
        ("I duck behind a stack of crates.", None),
        ("/attack I freeze his wet sleeve to the crate beside him.", 20),
    ],
}
RUNS = 2

for name, actions in STORIES.items():
    for run in range(1, RUNS + 1):
        turns = []
        for number, (action, roll) in enumerate(actions, start=1):
            outcome = None
            if roll is not None:
                app.random.randint = lambda low, high: roll
                outcome = app.decide_outcome(action)
            narration = narrate(turns, action, outcome)
            turns.append({"action": action, "narration": narration})
            print(f"\n=== {name}, run {run}, turn {number} ===\n> {action}\n\n{narration}", flush=True)
