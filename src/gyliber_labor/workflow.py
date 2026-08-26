from .model import Output
from .priority import sort_outputs


class Workflow:
    def __init__(self, outputs: list[Output]):
        self.outputs = outputs
        self.current: Output | None = None
        self._seen: set[str] = set()

    def start(self) -> Output | None:
        self._seen.clear()
        self.current = self._select_next()
        return self.current

    def next(self) -> Output | None:
        if self.current is not None:
            self._seen.add(self.current.id)

        self.current = self._select_next()
        return self.current

    def complete_current(self) -> Output | None:
        if self.current is not None:
            self.current.completed = True
            self._seen.discard(self.current.id)

        self.current = self._select_next()
        return self.current

    def refresh(self, outputs: list[Output]) -> None:
        current_id = self.current.id if self.current is not None else None

        self.outputs = outputs

        if current_id is not None:
            for output in outputs:
                if output.id == current_id:
                    self.current = output
                    break

    def _select_next(self) -> Output | None:
        ordered = sort_outputs(self.outputs)

        if not ordered:
            return None

        unseen = [
            output
            for output in ordered
            if output.id not in self._seen
        ]

        if unseen:
            return unseen[0]

        self._seen.clear()

        if self.current is None:
            return ordered[0]

        for output in ordered:
            if output.id != self.current.id:
                return output

        return ordered[0]