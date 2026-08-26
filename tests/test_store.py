from datetime import datetime

from gyliber_labor.model import Output
from gyliber_labor.store import OutputStore


def test_output_can_be_saved_and_loaded(tmp_path):
    store = OutputStore(tmp_path)

    output = Output(
        id="001",
        context="Test",
        title="Test output",
        deadline=datetime(2026, 8, 27, 12, 0),
        priority=5,
    )

    store.save(output)

    loaded = store.load_active()

    assert len(loaded) == 1
    assert loaded[0].id == "001"
    assert loaded[0].context == "Test"
    assert loaded[0].title == "Test output"
    assert loaded[0].deadline == datetime(2026, 8, 27, 12, 0)
    assert loaded[0].priority == 5
    assert loaded[0].completed is False


def test_completed_output_is_persisted(tmp_path):
    store = OutputStore(tmp_path)

    output = Output(
        id="001",
        context="Test",
        title="Test output",
        deadline=datetime(2026, 8, 27),
    )

    store.save(output)
    store.complete(output)

    loaded = store.load_active()

    assert len(loaded) == 1
    assert loaded[0].completed is True