import json
from dataclasses import asdict
from datetime import datetime
from pathlib import Path

from .model import Output


class OutputStore:
    def __init__(
        self,
        active_directory: Path,
        completed_directory: Path | None = None,
    ):
        self.active_directory = active_directory
        self.completed_directory = (
            completed_directory
            if completed_directory is not None
            else active_directory.parent / "completed"
        )

        self.active_directory.mkdir(parents=True, exist_ok=True)
        self.completed_directory.mkdir(parents=True, exist_ok=True)

    def load_active(self) -> list[Output]:
        outputs = []

        for path in sorted(self.active_directory.glob("*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            data["deadline"] = datetime.fromisoformat(data["deadline"])
            outputs.append(Output(**data))

        return outputs

    def save(self, output: Output) -> None:
        path = self.active_directory / f"{output.id}.json"
        self._write_output(path, output)

    def complete(self, output: Output) -> None:
        output.completed = True

        active_path = self.active_directory / f"{output.id}.json"
        completed_path = self.completed_directory / f"{output.id}.json"

        self._write_output(completed_path, output)

        if active_path.exists():
            active_path.unlink()

    @staticmethod
    def _write_output(path: Path, output: Output) -> None:
        data = asdict(output)
        data["deadline"] = output.deadline.isoformat()

        path.write_text(
            json.dumps(data, indent=2) + "\n",
            encoding="utf-8",
        )

    def load_completed(self) -> list[Output]:
        outputs = []

        for path in sorted(self.completed_directory.glob("*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            data["deadline"] = datetime.fromisoformat(data["deadline"])
            outputs.append(Output(**data))

        return outputs

    def externalized_count(self) -> int:
        return len(list(self.completed_directory.glob("*.json")))