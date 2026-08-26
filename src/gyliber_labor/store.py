import json
from dataclasses import asdict
from datetime import datetime
from pathlib import Path

from .model import Output


class OutputStore:
    def __init__(self, directory: Path):
        self.directory = directory
        self.directory.mkdir(parents=True, exist_ok=True)

    def load_active(self) -> list[Output]:
        outputs = []

        for path in sorted(self.directory.glob("*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            data["deadline"] = datetime.fromisoformat(data["deadline"])
            outputs.append(Output(**data))

        return outputs

    def save(self, output: Output) -> None:
        path = self.directory / f"{output.id}.json"
        data = asdict(output)
        data["deadline"] = output.deadline.isoformat()

        path.write_text(
            json.dumps(data, indent=2),
            encoding="utf-8",
        )

    def complete(self, output: Output) -> None:
        output.completed = True
        self.save(output)