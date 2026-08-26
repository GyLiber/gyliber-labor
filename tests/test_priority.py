from datetime import datetime

from gyliber_labor.model import Output
from gyliber_labor.priority import sort_outputs


def make_output(
    output_id: str,
    deadline: datetime,
    priority: int = 0,
    completed: bool = False,
    sequence: int = 0,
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
        sequence=sequence,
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


def test_sequence_breaks_complete_tie():
    deadline = datetime(2026, 8, 27)

    outputs = [
        make_output("second", deadline, sequence=2),
        make_output("first", deadline, sequence=1),
    ]

    ordered = sort_outputs(outputs)

    assert [output.id for output in ordered] == ["first", "second"]

def test_deadline_prevents_course_round_robin_from_overriding_urgency():
    outputs = [
        make_output(
            "course-a",
            datetime(2026, 8, 30),
            sequence=1,
        ),
        make_output(
            "course-b",
            datetime(2026, 8, 27),
            sequence=2,
        ),
        make_output(
            "course-c",
            datetime(2026, 9, 2),
            sequence=3,
        ),
    ]

    ordered = sort_outputs(outputs)

    assert ordered[0].id == "course-b"