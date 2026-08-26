from datetime import datetime

from gyliber_labor.model import Output
from gyliber_labor.store import OutputStore


def make_output() -> Output:
    return Output(
        id="001",
        context="Test Context",
        assessment="Test Assessment",
        question="Question 1",
        instruction="Write one correct line.",
        deadline=datetime(2026, 8, 27, 12, 0),
        priority=5,
    )


def test_output_can_be_saved_and_loaded(tmp_path):
    store = OutputStore(tmp_path)

    store.save(make_output())

    loaded = store.load_active()

    assert len(loaded) == 1

    output = loaded[0]

    assert output.id == "001"
    assert output.context == "Test Context"
    assert output.assessment == "Test Assessment"
    assert output.question == "Question 1"
    assert output.instruction == "Write one correct line."
    assert output.deadline == datetime(2026, 8, 27, 12, 0)
    assert output.priority == 5
    assert output.completed is False


def test_completed_output_is_persisted(tmp_path):
    store = OutputStore(tmp_path)

    output = make_output()

    store.save(output)
    store.complete(output)

    loaded = store.load_active()

    assert len(loaded) == 1
    assert loaded[0].completed is True