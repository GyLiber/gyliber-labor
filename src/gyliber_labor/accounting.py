from dataclasses import dataclass


@dataclass(frozen=True)
class Externalization:
    completed: int

    @property
    def count(self) -> int:
        return self.completed