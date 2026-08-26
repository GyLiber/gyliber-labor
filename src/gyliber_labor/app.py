from pathlib import Path

from .store import OutputStore
from .tui import run_tui
from .workflow import Workflow


DATA_DIRECTORY = Path("data/active")


def run() -> None:
    store = OutputStore(DATA_DIRECTORY)
    workflow = Workflow(store.load_active())

    if workflow.start() is None:
        print("No active outputs.")
        return

    def complete(output):
        store.complete(output)

    run_tui(
        workflow,
        complete,
        store.load_active,
    )