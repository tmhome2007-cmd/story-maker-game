from model import narrate

ACTIONS = [
    'I walk up to the inspector and say: "You look tired. Long night?"',
    "I hold out my hand and wait for his answer.",
    'I say: "My name is Lena. I only repair nets."',
    "I sit down on a crate and watch him.",
    "I freeze the puddle under his left boot.",
]
RUNS = 2

for run in range(1, RUNS + 1):
    turns = []
    for number, action in enumerate(ACTIONS, start=1):
        narration = narrate(turns, action)
        turns.append({"action": action, "narration": narration})
        print(f"\n=== Run {run}, turn {number} ===\n> {action}\n\n{narration}", flush=True)
