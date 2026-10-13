import json
from datetime import datetime

import pytest

from gyliber_labor.morning import morning_report
from gyliber_labor.model import Output
from gyliber_labor.store import OutputStore
from gyliber_labor.workflow import Workflow
from gyliber_labor.decomposition import validate_decomposition, activate_prepared


def output(key, day=14, depends=None):
    return Output(key, "Mathematics", "Tutorial", key, "Write verified proof line.",
                  datetime(2026, 10, day, 12), depends_on=depends or [])


def test_archived_prerequisite_unlocks_work_after_restart(tmp_path):
    store = OutputStore(tmp_path / "active")
    first, second = output("first"), output("second", depends=["first"])
    store.save(first)
    store.save(second)
    store.complete(first)
    resumed = Workflow(store.load_active(), {x.id for x in store.load_completed()})
    assert resumed.start().id == "second"


def test_morning_report_is_read_only_and_surfaces_overdue(tmp_path):
    store = OutputStore(tmp_path / "active")
    store.save(output("old", 10))
    store.save(output("new", 16))
    before = {p.name: p.read_bytes() for p in store.active_directory.glob("*.json")}
    report = morning_report(store, datetime(2026, 10, 14, 8))
    assert "Overdue: 1" in report
    assert "Overdue IDs: old" in report
    assert "Produce: Write verified proof line." in report
    assert before == {p.name: p.read_bytes() for p in store.active_directory.glob("*.json")}


def test_activate_refuses_overwrite_without_partial_moves(tmp_path):
    prepared, active = tmp_path / "prepared", tmp_path / "active"
    prepared.mkdir()
    active.mkdir()
    for path in [prepared / "a.json", prepared / "b.json", active / "b.json"]:
        path.write_text('{"preserved": true}')
    with pytest.raises(ValueError, match="already exist"):
        activate_prepared(prepared, active)
    assert (prepared / "a.json").exists()
    assert (prepared / "b.json").exists()
    assert (active / "b.json").read_text() == '{"preserved": true}'


def test_rejects_cycle_even_when_all_ids_exist():
    def rec(key, parents):
        return dict(id=key, context="x", assessment="y", question="z",
                    instruction="w", deadline="2026-10-14T12:00:00",
                    priority=0, output_type="direct", depends_on=parents)
    with pytest.raises(ValueError, match="Circular dependency"):
        validate_decomposition([rec("a", ["b"]), rec("b", ["a"])])


def test_empty_morning_report(tmp_path):
    assert "No active outputs" in morning_report(OutputStore(tmp_path / "active"), datetime(2026, 10, 14))
