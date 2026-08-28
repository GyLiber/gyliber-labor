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


def test_completed_output_is_moved_to_completed_directory(tmp_path):
    active = tmp_path / "active"
    completed = tmp_path / "completed"

    store = OutputStore(
        active,
        completed,
    )

    output = make_output()

    store.save(output)

    active_path = active / "001.json"
    completed_path = completed / "001.json"

    assert active_path.exists()
    assert not completed_path.exists()

    store.complete(output)

    assert not active_path.exists()
    assert completed_path.exists()

    data = completed_path.read_text(encoding="utf-8")

    assert '"completed": true' in data

def test_completed_output_is_not_returned_by_active_loader(tmp_path):
    active = tmp_path / "active"
    completed = tmp_path / "completed"

    store = OutputStore(
        active,
        completed,
    )

    output = make_output()

    store.save(output)
    store.complete(output)

    assert store.load_active() == []