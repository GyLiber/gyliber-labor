"""Read-only morning orientation: no edits, scheduling claims, or hidden activation."""
from datetime import datetime
from .priority import sort_outputs
from .workflow import Workflow


def morning_report(store, now: datetime) -> str:
    active = store.load_active()
    completed_ids = {item.id for item in store.load_completed()}
    if not active:
        return "No active outputs. Prepare relevant work before starting."
    overdue = [item for item in active if item.deadline < now]
    workflow = Workflow(active, completed_ids)
    current = workflow.start(now)
    lines = [f"Active: {len(active)} | Overdue: {len(overdue)} | Archived complete: {len(completed_ids)}"]
    if overdue:
        lines.append("Review overdue records: deadlines do not prove these tasks remain relevant.")
        lines.append("Overdue IDs: " + ", ".join(item.id for item in sort_outputs(overdue)[:8]))
    if current is None:
        lines.append("No executable output: resolve incomplete, missing, or cyclic dependencies.")
    else:
        lines.append(f"NEXT: {current.id} | {current.context} / {current.assessment}")
        lines.append(f"Produce: {current.instruction}")
        lines.append(f"Deadline recorded: {current.deadline.isoformat(sep=' ')}")
        lines.append("Only mark done after the external artifact exists and has been checked.")
    return "\n".join(lines)
