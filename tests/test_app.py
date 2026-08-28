from pathlib import Path

from gyliber_labor import app


def test_prepare_promotes_decomposition(tmp_path, monkeypatch, capsys):
    decomposition = tmp_path / "decomposition.json"
    active = tmp_path / "active"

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

    monkeypatch.setattr(app, "DATA_DIRECTORY", active)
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
    assert (active / "example.json").exists()


def test_prepare_rejects_invalid_decomposition(
    tmp_path,
    monkeypatch,
    capsys,
):
    decomposition = tmp_path / "decomposition.json"
    active = tmp_path / "active"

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

    monkeypatch.setattr(app, "DATA_DIRECTORY", active)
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
    assert not active.exists()