from datetime import datetime

from gyliber_labor.model import Output
from gyliber_labor.workflow import Workflow


def make_output(
    output_id: str,
    deadline: datetime,
) -> Output:
    return Output(
        id=output_id,
        context="Test",
        assessment="Test",
        question=output_id,
        instruction="Write one correct line.",
        deadline=deadline,
    )


def test_start_selects_highest_priority_output():
    outputs = [
        make_output("later", datetime(2026, 8, 30)),
        make_output("earlier", datetime(2026, 8, 27)),
    ]

    workflow = Workflow(outputs)

    current = workflow.start()

    assert current is not None
    assert current.id == "earlier"


def test_next_recalculates_and_does_not_complete_current():
    outputs = [
        make_output("first", datetime(2026, 8, 27)),
        make_output("second", datetime(2026, 8, 28)),
    ]

    workflow = Workflow(outputs)

    first = workflow.start()
    second = workflow.next()

    assert first is not None
    assert second is not None

    assert first.id == "first"
    assert second.id == "second"
    assert first.completed is False


def test_done_removes_current_from_active_work():
    outputs = [
        make_output("first", datetime(2026, 8, 27)),
        make_output("second", datetime(2026, 8, 28)),
    ]

    workflow = Workflow(outputs)

    first = workflow.start()
    second = workflow.complete_current()

    assert first is not None
    assert second is not None

    assert first.completed is True
    assert second.id == "second"


def test_done_with_one_output_leaves_no_active_output():
    outputs = [
        make_output("only", datetime(2026, 8, 27)),
    ]

    workflow = Workflow(outputs)

    current = workflow.start()
    next_output = workflow.complete_current()

    assert current is not None
    assert current.id == "only"
    assert next_output is None

def test_next_uses_new_priority_order():
    outputs = [
        make_output("current", datetime(2026, 8, 27)),
        make_output("other", datetime(2026, 8, 30)),
        make_output("urgent", datetime(2026, 8, 29)),
    ]

    workflow = Workflow(outputs)

    current = workflow.start()

    assert current is not None
    assert current.id == "current"

    next_output = workflow.next()

    assert next_output is not None
    assert next_output.id == "urgent"

def test_next_changes_current_without_completing_it():
    outputs = [
        make_output("first", datetime(2026, 8, 27)),
        make_output("second", datetime(2026, 8, 28)),
    ]

    workflow = Workflow(outputs)

    first = workflow.start()
    second = workflow.next()

    assert first is not None
    assert second is not None
    assert first.id == "first"
    assert second.id == "second"
    assert first.completed is False
    assert second.completed is False
    assert workflow.current is second

def test_next_visits_every_active_output_before_repeating():
    outputs = [
        make_output("first", datetime(2026, 8, 27)),
        make_output("second", datetime(2026, 8, 28)),
        make_output("third", datetime(2026, 8, 29)),
    ]

    workflow = Workflow(outputs)

    assert workflow.start().id == "first"
    assert workflow.next().id == "second"
    assert workflow.next().id == "third"
    assert workflow.next().id == "first"

def test_completed_output_is_removed_from_rotation():
    outputs = [
        make_output("first", datetime(2026, 8, 27)),
        make_output("second", datetime(2026, 8, 28)),
        make_output("third", datetime(2026, 8, 29)),
    ]

    workflow = Workflow(outputs)

    assert workflow.start().id == "first"
    assert workflow.next().id == "second"

    completed = workflow.complete_current()

    assert completed is not None
    assert completed.id == "third"

    assert workflow.next().id == "first"

def test_rotation_starts_with_priority_order():
    outputs = [
        make_output("third", datetime(2026, 8, 29)),
        make_output("first", datetime(2026, 8, 27)),
        make_output("second", datetime(2026, 8, 28)),
    ]

    workflow = Workflow(outputs)

    assert workflow.start().id == "first"
    assert workflow.next().id == "second"
    assert workflow.next().id == "third"

def test_refresh_does_not_change_current_output():
    outputs = [
        make_output("current", datetime(2026, 8, 28)),
        make_output("other", datetime(2026, 8, 30)),
    ]

    workflow = Workflow(outputs)

    current = workflow.start()

    assert current is not None
    assert current.id == "current"

    refreshed_outputs = [
        make_output("current", datetime(2026, 8, 31)),
        make_output("other", datetime(2026, 8, 27)),
    ]

    workflow.refresh(refreshed_outputs)

    assert workflow.current is not None
    assert workflow.current.id == "current"

def test_next_uses_refreshed_background():
    outputs = [
        make_output("current", datetime(2026, 8, 28)),
        make_output("other", datetime(2026, 8, 30)),
    ]

    workflow = Workflow(outputs)

    assert workflow.start().id == "current"

    refreshed_outputs = [
        make_output("current", datetime(2026, 8, 31)),
        make_output("other", datetime(2026, 8, 27)),
    ]

    workflow.refresh(refreshed_outputs)

    assert workflow.next().id == "other"

def test_next_sees_changed_deadline_after_refresh():
    outputs = [
        make_output("current", datetime(2026, 8, 28)),
        make_output("other", datetime(2026, 8, 30)),
    ]

    workflow = Workflow(outputs)

    assert workflow.start().id == "current"

    refreshed_outputs = [
        make_output("current", datetime(2026, 8, 31)),
        make_output("other", datetime(2026, 8, 27)),
    ]

    workflow.refresh(refreshed_outputs)

    assert workflow.next().id == "other"

def test_urgent_output_overrides_rotation():
    from datetime import timedelta

    now = datetime(2026, 8, 27, 8, 0)

    outputs = [
        make_output("first", now + timedelta(hours=2)),
        make_output("second", now + timedelta(days=3)),
        make_output("third", now + timedelta(days=4)),
    ]

    workflow = Workflow(outputs)

    assert workflow.start(now).id == "first"

    next_output = workflow.next(now)

    assert next_output is not None
    assert next_output.id == "second"

def test_newly_urgent_output_can_break_rotation():
    from datetime import timedelta

    now = datetime(2026, 8, 27, 8, 0)

    outputs = [
        make_output("first", now + timedelta(days=3)),
        make_output("second", now + timedelta(days=4)),
        make_output("third", now + timedelta(days=5)),
    ]

    workflow = Workflow(outputs)

    assert workflow.start(now).id == "first"
    assert workflow.next(now).id == "second"

    refreshed_outputs = [
        make_output("first", now + timedelta(days=3)),
        make_output("second", now + timedelta(days=4)),
        make_output("third", now + timedelta(hours=2)),
    ]

    workflow.refresh(refreshed_outputs)

    assert workflow.next(now).id == "third"

def test_output_with_uncompleted_dependency_is_not_selected():
    prerequisite = make_output(
        "prerequisite",
        datetime(2026, 8, 27),
    )

    dependent = make_output(
        "dependent",
        datetime(2026, 8, 28),
    )

    dependent.depends_on = ["prerequisite"]

    workflow = Workflow([prerequisite, dependent])

    current = workflow.start()

    assert current is not None
    assert current.id == "prerequisite"

def test_all_dependencies_must_be_completed():
    first = make_output(
        "first",
        datetime(2026, 8, 27),
    )

    second = make_output(
        "second",
        datetime(2026, 8, 28),
    )

    dependent = make_output(
        "dependent",
        datetime(2026, 8, 29),
    )

    dependent.depends_on = ["first", "second"]

    first.completed = True

    workflow = Workflow(
        [first, second, dependent]
    )

    current = workflow.start()

    assert current is not None
    assert current.id == "second"

def test_preparation_output_unlocks_direct_output():
    preparation = make_output(
        "definition",
        datetime(2026, 8, 30),
    )

    preparation.output_type = "preparation"

    direct = make_output(
        "proof-line",
        datetime(2026, 8, 30),
    )

    direct.output_type = "direct"
    direct.depends_on = ["definition"]

    workflow = Workflow([preparation, direct])

    assert workflow.start().id == "definition"

    preparation.completed = True

    workflow.refresh([preparation, direct])

    assert workflow.next().id == "proof-line"

def test_completed_urgent_outputs_fall_back_to_remaining_active_output():
    from datetime import datetime

    overdue_one = Output(
        id="001",
        context="Test",
        assessment="Test",
        question="Question 1",
        instruction="First output.",
        deadline=datetime(2026, 8, 20, 12, 0),
        priority=0,
        completed=False,
        sequence=0,
    )

    overdue_two = Output(
        id="002",
        context="Test",
        assessment="Test",
        question="Question 2",
        instruction="Second output.",
        deadline=datetime(2026, 8, 21, 12, 0),
        priority=0,
        completed=False,
        sequence=0,
    )

    future = Output(
        id="003",
        context="Test",
        assessment="Test",
        question="Question 3",
        instruction="Third output.",
        deadline=datetime(2026, 9, 5, 12, 0),
        priority=0,
        completed=False,
        sequence=0,
    )

    workflow = Workflow(
        [
            overdue_one,
            overdue_two,
            future,
        ]
    )

    now = datetime(2026, 8, 28, 18, 0)

    assert workflow.start(now).id == "001"

    workflow.complete_current(now)

    assert workflow.current.id == "002"

    workflow.complete_current(now)

    assert workflow.current is not None
    assert workflow.current.id == "003"