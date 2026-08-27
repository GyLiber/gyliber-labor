import json

from gyliber_labor.decomposition import load_decomposition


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