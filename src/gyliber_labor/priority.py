from datetime import datetime, timedelta

from .model import Output

URGENCY_WINDOW = timedelta(hours=24)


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

def is_urgent(output, now: datetime) -> bool:
    return output.deadline <= now + URGENCY_WINDOW