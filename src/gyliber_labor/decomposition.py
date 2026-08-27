import json
from pathlib import Path


def load_decomposition(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("Decomposition file must contain a JSON array.")

    return data