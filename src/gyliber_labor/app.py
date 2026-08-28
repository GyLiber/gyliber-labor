import sys
from pathlib import Path

from .decomposition import load_decomposition, promote_decomposition
from .store import OutputStore
from .tui import run_tui
from .workflow import Workflow
from .paths import ACTIVE_DIRECTORY, PREPARED_DIRECTORY


def run() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "prepare":
        prepare(sys.argv[2:])
        return

    start_workflow()


def prepare(arguments: list[str]) -> None:
    if len(arguments) != 1:
        print("Usage: gyliber prepare <decomposition-file>")
        return

    path = Path(arguments[0])

    try:
        records = load_decomposition(path)
        outputs = promote_decomposition(records, ACTIVE_DIRECTORY)
    except (OSError, ValueError) as error:
        print(f"Preparation failed: {error}")
        return

    print(f"Prepared {len(outputs)} output(s).")


def start_workflow() -> None:
    store = OutputStore(ACTIVE_DIRECTORY)
    workflow = Workflow(store.load_active())

    if workflow.start() is None:
        print("No active outputs.")
        return

    def complete(output):
        store.complete(output)
        workflow.complete_current()

    run_tui(
        workflow,
        complete,
        store.load_active,
    )