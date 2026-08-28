from pathlib import Path

from gyliber_labor import app


def test_prepare_promotes_decomposition(tmp_path, monkeypatch, capsys):
    decomposition = tmp_path / "decomposition.json"
    prepared = tmp_path / "prepared"

    decomposition.write_text(
        """
[
  {
    "id": "example",
    "context": "Mathematics",
    "assessment": "Tutorial 1",
    "question": "Question 1",
    "instruction": "Write one correct line.",
    "deadline": "2026-08-28T06:00:00",
    "priority": 0,
    "output_type": "direct",
    "depends_on": []
  }
]
""",
        encoding="utf-8",
    )

    monkeypatch.setattr(
        app,
        "PREPARED_DIRECTORY",
        prepared,
    )
    monkeypatch.setattr(
        app.sys,
        "argv",
        [
            "gyliber",
            "prepare",
            str(decomposition),
        ],
    )

    app.run()

    output = capsys.readouterr().out

    assert output == "Prepared 1 output(s).\n"
    assert (prepared / "example.json").exists()


def test_prepare_rejects_invalid_decomposition(
    tmp_path,
    monkeypatch,
    capsys,
):
    decomposition = tmp_path / "decomposition.json"
    prepared = tmp_path / "prepared"

    decomposition.write_text(
        """
[
  {
    "id": "example",
    "context": "Mathematics",
    "assessment": "Tutorial 1",
    "question": "Question 1",
    "instruction": "Write one correct line.",
    "deadline": "invalid",
    "priority": 0,
    "output_type": "direct",
    "depends_on": []
  }
]
""",
        encoding="utf-8",
    )

    monkeypatch.setattr(
        app,
        "PREPARED_DIRECTORY",
        prepared,
    )
    monkeypatch.setattr(
        app.sys,
        "argv",
        [
            "gyliber",
            "prepare",
            str(decomposition),
        ],
    )

    app.run()

    output = capsys.readouterr().out

    assert output.startswith("Preparation failed:")
    assert not prepared.exists()

def test_completion_persists_before_workflow_advances(tmp_path):
    from datetime import datetime

    from gyliber_labor.model import Output
    from gyliber_labor.store import OutputStore
    from gyliber_labor.workflow import Workflow

    active = tmp_path / "active"
    completed = tmp_path / "completed"

    store = OutputStore(active, completed)

    first = Output(
        id="001",
        context="Mathematics",
        assessment="Tutorial 1",
        question="Question 1",
        instruction="First output.",
        deadline=datetime(2026, 8, 28, 6, 0),
    )

    second = Output(
        id="002",
        context="Computer Science",
        assessment="Tutorial 1",
        question="Question 1",
        instruction="Second output.",
        deadline=datetime(2026, 8, 28, 6, 0),
    )

    store.save(first)
    store.save(second)

    workflow = Workflow(store.load_active())
    assert workflow.start() is not None
    assert workflow.current.id == "001"

    def complete(output):
        store.complete(output)
        workflow.complete_current()

    complete(workflow.current)

    assert not (active / "001.json").exists()
    assert (completed / "001.json").exists()
    assert workflow.current is not None
    assert workflow.current.id == "002"

def test_activate_command_moves_prepared_outputs(
    tmp_path,
    monkeypatch,
    capsys,
):
    prepared = tmp_path / "prepared"
    active = tmp_path / "active"

    prepared.mkdir()

    source = prepared / "example.json"

    source.write_text(
        "{}",
        encoding="utf-8",
    )

    monkeypatch.setattr(app, "PREPARED_DIRECTORY", prepared)
    monkeypatch.setattr(app, "ACTIVE_DIRECTORY", active)

    monkeypatch.setattr(
        app.sys,
        "argv",
        [
            "gyliber",
            "activate",
        ],
    )

    app.run()

    output = capsys.readouterr().out

    assert output == "Activated 1 output(s).\n"
    assert not source.exists()
    assert (active / "example.json").exists()