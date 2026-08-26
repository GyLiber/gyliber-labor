from .model import Output


def sort_outputs(outputs: list[Output]) -> list[Output]:
    active = [output for output in outputs if not output.completed]

    return sorted(
        active,
        key=lambda output: (
            output.deadline,
            -output.priority,
        ),
    )