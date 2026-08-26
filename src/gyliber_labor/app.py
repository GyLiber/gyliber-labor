from pathlib import Path

from .priority import sort_outputs
from .store import OutputStore
from .tui import run_tui


DATA_DIRECTORY = Path("data/active")


def run() -> None:
    store = OutputStore(DATA_DIRECTORY)
    outputs = sort_outputs(store.load_active())

    if not outputs:
        print("No active outputs.")
        return

    current_index = 0

    while outputs:
        current = outputs[current_index]

        action = {"value": None}

        def done(output):
            store.complete(output)
            action["value"] = "done"

        def next_output(output):
            action["value"] = "next"

        run_tui(current, done, next_output)

        if action["value"] == "done":
            outputs = sort_outputs(store.load_active())

            if not outputs:
                break

            current_index = 0

        elif action["value"] == "next":
            if len(outputs) > 1:
                current_index = (current_index + 1) % len(outputs)
            else:
                current_index = 0

        else:
            break