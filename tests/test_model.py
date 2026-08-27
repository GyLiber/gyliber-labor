from datetime import datetime

from gyliber_labor.model import Output


def test_output_supports_atomic_output_metadata():
    output = Output(
        id="math344-t1-q1-definition",
        context="Mathematics",
        assessment="Tutorial 1",
        question="Question 1",
        instruction="Write the definition of a countable set.",
        deadline=datetime(2026, 8, 30),
        output_type="preparation",
        depends_on=[],
    )

    assert output.output_type == "preparation"
    assert output.depends_on == []


def test_output_dependency_list_is_independent():
    first = Output(
        id="first",
        context="Test",
        assessment="Test",
        question="Question 1",
        instruction="Write one correct line.",
        deadline=datetime(2026, 8, 30),
    )

    second = Output(
        id="second",
        context="Test",
        assessment="Test",
        question="Question 2",
        instruction="Write one correct line.",
        deadline=datetime(2026, 8, 30),
    )

    first.depends_on.append("prerequisite")

    assert first.depends_on == ["prerequisite"]
    assert second.depends_on == []