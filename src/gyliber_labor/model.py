from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Output:
    id: str
    context: str
    assessment: str
    question: str
    instruction: str
    deadline: datetime
    priority: int = 0
    completed: bool = False
    sequence: int = 0
    output_type: str = "direct"
    depends_on: list[str] = field(default_factory=list)