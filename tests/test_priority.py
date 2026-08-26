from datetime import datetime

from gyliber_labor.model import Output
from gyliber_labor.priority import sort_outputs


def test_earliest_deadline_is_first():
    outputs = [
        Output(
            id="late",
            context="Course B",
            title="Later output",
            deadline=datetime(2026, 8, 30),
        ),
        Output(
            id="early",
            context="Course A",
            title="Earlier output",
            deadline=datetime(2026, 8, 27),
        ),
    ]

    ordered = sort_outputs(outputs)

    assert [output.id for output in ordered] == ["early", "late"]


def test_completed_outputs_are_excluded():
    outputs = [
        Output(
            id="done",
            context="Course A",
            title="Completed output",
            deadline=datetime(2026, 8, 27),
            completed=True,
        ),
        Output(
            id="active",
            context="Course B",
            title="Active output",
            deadline=datetime(2026, 8, 28),
        ),
    ]

    ordered = sort_outputs(outputs)

    assert [output.id for output in ordered] == ["active"]


def test_priority_breaks_equal_deadline():
    deadline = datetime(2026, 8, 27)

    outputs = [
        Output(
            id="low",
            context="Course A",
            title="Low priority",
            deadline=deadline,
            priority=1,
        ),
        Output(
            id="high",
            context="Course B",
            title="High priority",
            deadline=deadline,
            priority=10,
        ),
    ]

    ordered = sort_outputs(outputs)

    assert [output.id for output in ordered] == ["high", "low"]