"""JSONL helpers for the Template's Python simulation."""

from datetime import datetime, timezone
import json
from pathlib import Path

_EVENTS_FILE = Path(__file__).with_name("janus_events.jsonl")


def _append(event, events_file):
    event["simulated"] = True
    event["ts"] = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    with Path(events_file).open("a", encoding="utf-8") as log:
        log.write(json.dumps(event) + "\n")


def trace(name, payload=None, *, events_file=_EVENTS_FILE):
    """Append an observed name to a simulation file."""
    _append({"type": "trace", "name": name, "payload": payload}, events_file)


def expect(name, *, events_file=_EVENTS_FILE):
    """Append an expected name to a simulation file."""
    _append({"type": "expect", "name": name}, events_file)


def evaluate(*, events_file=_EVENTS_FILE):
    """Print the names observed and missing in one simulation file."""
    events = set()
    expected = set()
    path = Path(events_file)
    if path.exists():
        with path.open(encoding="utf-8") as log:
            for number, line in enumerate(log, start=1):
                event = json.loads(line)
                if not isinstance(event, dict):
                    raise ValueError(f"{path}:{number}: expected a JSON object")
                if event.get("type") == "trace":
                    events.add(event["name"])
                elif event.get("type") == "expect":
                    expected.add(event["name"])

    found = events & expected
    missing = expected - events
    print(f"E+: {sorted(found)}")
    print(f"E-: {sorted(missing)}")
    for name in sorted(missing):
        _append({"type": "governance", "name": "OMISSION_DETECTED", "expected": name}, path)


def human_decision(decision, rationale, *, events_file=_EVENTS_FILE):
    """Append a simulated decision row."""
    _append(
        {"type": "governance", "name": "HUMAN_DECISION", "decision": decision, "rationale": rationale},
        events_file,
    )
