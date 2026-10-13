import json
from datetime import datetime
from pathlib import Path

from .model import Output


VALID_OUTPUT_TYPES = {"direct", "preparation"}

REQUIRED_FIELDS = {
    "id",
    "context",
    "assessment",
    "question",
    "instruction",
    "deadline",
    "priority",
    "output_type",
    "depends_on",
}


def load_decomposition(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("Decomposition file must contain a JSON array.")

    return data


def validate_decomposition(records: list[dict]) -> None:
    ids = set()

    for record in records:
        if not isinstance(record, dict):
            raise ValueError("Each decomposition record must be an object.")

        missing = REQUIRED_FIELDS - record.keys()

        if missing:
            raise ValueError(
                f"Missing required fields: {sorted(missing)}"
            )

        output_id = record["id"]

        if not isinstance(output_id, str) or not output_id:
            raise ValueError("Output id must be a non-empty string.")

        if output_id in ids:
            raise ValueError(f"Duplicate output id: {output_id}")

        ids.add(output_id)

        try:
            datetime.fromisoformat(record["deadline"])
        except (TypeError, ValueError):
            raise ValueError(
                f"Invalid deadline for output: {output_id}"
            )

        if record["output_type"] not in VALID_OUTPUT_TYPES:
            raise ValueError(
                f"Invalid output type for output: {output_id}"
            )

        if not isinstance(record["depends_on"], list):
            raise ValueError(
                f"depends_on must be a list for output: {output_id}"
            )

        for dependency_id in record["depends_on"]:
            if not isinstance(dependency_id, str) or not dependency_id:
                raise ValueError(
                    f"Invalid dependency for output: {output_id}"
                )

    record_ids = {record["id"] for record in records}

    for record in records:
        for dependency_id in record["depends_on"]:
            if dependency_id not in record_ids:
                raise ValueError(
                    f"Unknown dependency '{dependency_id}' "
                    f"for output: {record['id']}"
                )

    graph = {record["id"]: record["depends_on"] for record in records}
    visiting = set()
    visited = set()

    def visit(node):
        if node in visiting:
            raise ValueError(f"Circular dependency involving: {node}")
        if node in visited:
            return
        visiting.add(node)
        for dependency in graph[node]:
            visit(dependency)
        visiting.remove(node)
        visited.add(node)

    for node in graph:
        visit(node)


def convert_decomposition(records: list[dict]) -> list[Output]:
    validate_decomposition(records)

    return [
        Output(
            id=record["id"],
            context=record["context"],
            assessment=record["assessment"],
            question=record["question"],
            instruction=record["instruction"],
            deadline=datetime.fromisoformat(record["deadline"]),
            priority=record["priority"],
            output_type=record["output_type"],
            depends_on=record["depends_on"],
        )
        for record in records
    ]


def write_outputs(
    outputs: list[Output],
    directory: Path,
) -> None:
    directory.mkdir(parents=True, exist_ok=True)

    for output in outputs:
        path = directory / f"{output.id}.json"

        data = {
            "id": output.id,
            "context": output.context,
            "assessment": output.assessment,
            "question": output.question,
            "instruction": output.instruction,
            "deadline": output.deadline.isoformat(),
            "priority": output.priority,
            "completed": output.completed,
            "sequence": output.sequence,
            "output_type": output.output_type,
            "depends_on": output.depends_on,
        }

        path.write_text(
            json.dumps(data, indent=2) + "\n",
            encoding="utf-8",
        )


def prepare_decomposition(
    records: list[dict],
    prepared_directory: Path,
) -> list[Output]:
    outputs = convert_decomposition(records)
    write_outputs(outputs, prepared_directory)
    return outputs


def activate_prepared(
    prepared_directory: Path,
    active_directory: Path,
) -> int:
    prepared_files = sorted(prepared_directory.glob("*.json"))

    active_directory.mkdir(parents=True, exist_ok=True)

    # Never silently overwrite unfinished work. Validate the entire batch first.
    conflicts = [path.name for path in prepared_files if (active_directory / path.name).exists()]
    if conflicts:
        raise ValueError(f"Active outputs already exist: {', '.join(conflicts)}")

    for path in prepared_files:
        destination = active_directory / path.name
        path.replace(destination)

    return len(prepared_files)