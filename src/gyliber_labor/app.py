import sys
from pathlib import Path
from datetime import datetime

from .store import OutputStore
from .tui import run_tui
from .workflow import Workflow
from .paths import ACTIVE_DIRECTORY, PREPARED_DIRECTORY
from .morning import morning_report
from .decomposition import (
    activate_prepared,
    load_decomposition,
    prepare_decomposition,
)


def run() -> None:
    if len(sys.argv) > 1:
        command = sys.argv[1]

        if command == "prepare":
            prepare(sys.argv[2:])
            return

        if command == "activate":
            activate()
            return

        if command == "today":
            print(morning_report(OutputStore(ACTIVE_DIRECTORY), datetime.now()))
            return

    start_workflow()


def prepare(arguments: list[str]) -> None:
    if len(arguments) != 1:
        print("Usage: gyliber prepare <decomposition-file>")
        return

    path = Path(arguments[0])

    try:
        records = load_decomposition(path)
        outputs = prepare_decomposition(
            records,
            PREPARED_DIRECTORY,
        )
    except (OSError, ValueError) as error:
        print(f"Preparation failed: {error}")
        return

    print(f"Prepared {len(outputs)} output(s).")

def activate() -> None:
    try:
        count = activate_prepared(
            PREPARED_DIRECTORY,
            ACTIVE_DIRECTORY,
        )
    except (OSError, ValueError) as error:
        print(f"Activation failed: {error}")
        return

    print(f"Activated {count} output(s).")

def start_workflow() -> None:
    store = OutputStore(ACTIVE_DIRECTORY)
    workflow = Workflow(store.load_active(), {item.id for item in store.load_completed()})

    if workflow.start() is None:
        print("No active outputs.")
        return

    def complete(output):
        store.complete(output)
        return workflow.complete_current(datetime.now())

    run_tui(
        workflow,
        complete,
        store.load_active,
    )