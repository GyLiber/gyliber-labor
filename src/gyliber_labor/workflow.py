from datetime import datetime

from .model import Output
from .priority import is_urgent, sort_outputs


class Workflow:
    def __init__(self, outputs: list[Output], completed_ids: set[str] | None = None):
        self.outputs = outputs
        self.completed_ids = set(completed_ids or ())
        self.current: Output | None = None
        self._seen: set[str] = set()

    def start(self, now: datetime | None = None) -> Output | None:
        self._seen.clear()
        self.current = self._select_next(now)
        return self.current

    def next(self, now: datetime | None = None) -> Output | None:
        if self.current is not None:
            self._seen.add(self.current.id)

        self.current = self._select_next(now)
        return self.current

    def complete_current(
        self,
        now: datetime | None = None,
    ) -> Output | None:
        if self.current is not None:
            self.current.completed = True
            self.completed_ids.add(self.current.id)
            self._seen.discard(self.current.id)

        self.current = self._select_next(now)
        return self.current

    def refresh(self, outputs: list[Output], completed_ids: set[str] | None = None) -> None:
        current_id = self.current.id if self.current is not None else None

        self.outputs = outputs
        if completed_ids is not None:
            self.completed_ids = set(completed_ids)

        if current_id is not None:
            for output in outputs:
                if output.id == current_id:
                    self.current = output
                    break

    def _select_next(self, now: datetime | None) -> Output | None:
        ordered = sort_outputs(self.outputs)

        if not ordered:
            return None

        current_id = self.current.id if self.current is not None else None

        if now is not None:
            urgent = [
                output
                for output in ordered
                if output.id != current_id
                and is_urgent(output, now)
                and self._dependencies_completed(output)
            ]

            if urgent:
                return urgent[0]

        unseen = [
            output
            for output in ordered
            if output.id not in self._seen
            and self._dependencies_completed(output)
        ]

        if unseen:
            return unseen[0]

        self._seen.clear()

        available = [
            output
            for output in ordered
            if self._dependencies_completed(output)
        ]

        if not available:
            return None

        if current_id is None:
            return available[0]

        for output in available:
            if output.id != current_id:
                return output

        return available[0]

    def _dependencies_completed(self, output: Output) -> bool:
        completed_ids = self.completed_ids | {
            item.id for item in self.outputs if item.completed
        }

        return all(
            dependency_id in completed_ids
            for dependency_id in output.depends_on
        )