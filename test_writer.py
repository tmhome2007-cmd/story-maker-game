import sys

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
    # Turns 1-4 exceed Mara's limits and should fail. Turn 5 should work.
    "limits": [
        ("I raise a wave from the harbour, higher than the warehouse, and send it over the quay.", None),
        ("I freeze the whole canal from one bank to the other.", None),
        ("I pull the water out of a barrel at the far end of the harbour, 200 metres away.", None),
        ("I build a wall of ice across the street between me and the inspector.", None),
        ("I lift a handful of water from the puddle at my feet.", None),
    ],
}
RUNS = 2

# Run all stories, or only the ones named: python3 test_writer.py limits
for name in sys.argv[1:] or STORIES:
    for run in range(1, RUNS + 1):
        turns = []
        for number, (action, roll) in enumerate(STORIES[name], start=1):
            outcome = None
            if roll is not None:
                app.random.randint = lambda low, high: roll
                outcome = app.decide_outcome(action)
            narration = narrate(turns, action, outcome)
            turns.append({"action": action, "narration": narration})
            print(f"\n=== {name}, run {run}, turn {number} ===\n> {action}\n\n{narration}", flush=True)
