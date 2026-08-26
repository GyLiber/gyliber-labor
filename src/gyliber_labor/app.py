from pathlib import Path

from .store import OutputStore
from .tui import run_tui
from .workflow import Workflow


DATA_DIRECTORY = Path("data/active")


def run() -> None:
    store = OutputStore(DATA_DIRECTORY)
    outputs = store.load_active()

    workflow = Workflow(outputs)

    if workflow.start() is None:
        print("No active outputs.")
        return

    def complete(output):
        store.complete(output)

    run_tui(
        workflow,
        complete,
    )