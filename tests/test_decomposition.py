import json
from datetime import datetime

import pytest

from gyliber_labor.decomposition import (
    convert_decomposition,
    load_decomposition,
    validate_decomposition,
    activate_prepared,
    prepare_decomposition,
)


def test_load_decomposition(tmp_path):
    path = tmp_path / "decomposition.json"

    path.write_text(
        json.dumps(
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
                    "depends_on": [],
                }
            ]
        ),
        encoding="utf-8",
    )

    records = load_decomposition(path)

    assert len(records) == 1
    assert records[0]["id"] == "example"

def test_load_decomposition_rejects_non_array(tmp_path):
    path = tmp_path / "decomposition.json"

    path.write_text(
        json.dumps({"id": "not-an-array"}),
        encoding="utf-8",
    )

    try:
        load_decomposition(path)
    except ValueError as error:
        assert str(error) == "Decomposition file must contain a JSON array."
    else:
        raise AssertionError("Expected ValueError")

def valid_record():
    return {
        "id": "example",
        "context": "Mathematics",
        "assessment": "Tutorial 1",
        "question": "Question 1",
        "instruction": "Write one correct line.",
        "deadline": "2026-08-28T06:00:00",
        "priority": 0,
        "output_type": "direct",
        "depends_on": [],
    }


def test_validate_decomposition_accepts_valid_record():
    validate_decomposition([valid_record()])


def test_validate_decomposition_rejects_missing_field():
    record = valid_record()
    del record["instruction"]

    with pytest.raises(ValueError, match="Missing required fields"):
        validate_decomposition([record])


def test_validate_decomposition_rejects_duplicate_id():
    first = valid_record()
    second = valid_record()

    with pytest.raises(ValueError, match="Duplicate output id"):
        validate_decomposition([first, second])


def test_validate_decomposition_rejects_invalid_deadline():
    record = valid_record()
    record["deadline"] = "not-a-date"

    with pytest.raises(ValueError, match="Invalid deadline"):
        validate_decomposition([record])


def test_validate_decomposition_rejects_invalid_output_type():
    record = valid_record()
    record["output_type"] = "unknown"

    with pytest.raises(ValueError, match="Invalid output type"):
        validate_decomposition([record])


def test_validate_decomposition_rejects_unknown_dependency():
    record = valid_record()
    record["depends_on"] = ["does-not-exist"]

    with pytest.raises(ValueError, match="Unknown dependency"):
        validate_decomposition([record])


def test_convert_decomposition_creates_output():
    record = valid_record()

    outputs = convert_decomposition([record])

    assert len(outputs) == 1
    assert outputs[0].id == "example"
    assert outputs[0].deadline == datetime(2026, 8, 28, 6, 0)
    assert outputs[0].output_type == "direct"
    assert outputs[0].depends_on == []

def test_prepare_decomposition_writes_prepared_output(tmp_path):
    prepared = tmp_path / "prepared"

    outputs = prepare_decomposition(
        [valid_record()],
        prepared,
    )

    assert len(outputs) == 1

    path = prepared / "example.json"

    assert path.exists()

    data = json.loads(path.read_text(encoding="utf-8"))

    assert data["id"] == "example"
    assert data["output_type"] == "direct"
    assert data["depends_on"] == []

def test_activate_prepared_moves_outputs_to_active(tmp_path):
    prepared = tmp_path / "prepared"
    active = tmp_path / "active"

    prepare_decomposition(
        [valid_record()],
        prepared,
    )

    count = activate_prepared(
        prepared,
        active,
    )

    assert count == 1
    assert not (prepared / "example.json").exists()
    assert (active / "example.json").exists()

def test_invalid_decomposition_never_reaches_prepared(tmp_path):
    prepared = tmp_path / "prepared"

    record = valid_record()
    record["deadline"] = "invalid"

    with pytest.raises(ValueError):
        prepare_decomposition(
            [record],
            prepared,
        )

    assert not prepared.exists()