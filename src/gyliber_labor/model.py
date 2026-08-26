from dataclasses import dataclass
from datetime import datetime


@dataclass
class Output:
    id: str
    context: str
    title: str
    deadline: datetime
    priority: int = 0
    completed: bool = False