from datetime import datetime

from .model import Output


def sort_outputs(
    outputs: list[Output],
    now: datetime | None = None,
) -> list[Output]:
    if now is None:
        now = datetime.now()

    active = [output for output in outputs if not output.completed]

    return sorted(
        active,
        key=lambda output: (
            output.deadline,
            -output.priority,
            output.sequence,
        ),
    )