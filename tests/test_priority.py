from datetime import datetime

from gyliber_labor.model import Output
from gyliber_labor.priority import sort_outputs


def make_output(
    output_id: str,
    deadline: datetime,
    priority: int = 0,
    completed: bool = False,
) -> Output:
    return Output(
        id=output_id,
        context="Test Context",
        assessment="Test Assessment",
        question="Test Question",
        instruction="Test instruction",
        deadline=deadline,
        priority=priority,
        completed=completed,
    )


def test_earliest_deadline_is_first():
    outputs = [
        make_output("late", datetime(2026, 8, 30)),
        make_output("early", datetime(2026, 8, 27)),
    ]

    ordered = sort_outputs(outputs)

    assert [output.id for output in ordered] == ["early", "late"]


def test_completed_outputs_are_excluded():
    outputs = [
        make_output(
            "done",
            datetime(2026, 8, 27),
            completed=True,
        ),
        make_output(
            "active",
            datetime(2026, 8, 28),
        ),
    ]

    ordered = sort_outputs(outputs)

    assert [output.id for output in ordered] == ["active"]


def test_priority_breaks_equal_deadline():
    deadline = datetime(2026, 8, 27)

    outputs = [
        make_output("low", deadline, priority=1),
        make_output("high", deadline, priority=10),
    ]

    ordered = sort_outputs(outputs)

    assert [output.id for output in ordered] == ["high", "low"]