"""Run two independent JSONL simulations from a Template checkout."""

from pathlib import Path
import tempfile

import janus


def main():
    output_root = Path(__file__).resolve().parents[2] / ".janus-demo"
    output_root.mkdir(exist_ok=True)
    if output_root.is_symlink():
        raise RuntimeError("The demo output root must be a directory inside the checkout.")
    run_directory = Path(tempfile.mkdtemp(prefix="run-", dir=output_root))
    case_one = run_directory / "case-1.jsonl"
    case_two = run_directory / "case-2.jsonl"

    print("[CASE 1 - Happy path]")
    janus.expect("step_a", events_file=case_one)
    janus.trace("step_a", events_file=case_one)
    janus.evaluate(events_file=case_one)

    print("\n[CASE 2 - Governance gap]")
    janus.expect("step_b", events_file=case_two)
    janus.evaluate(events_file=case_two)
    print("Simulated OMISSION_DETECTED written to demo JSONL.")
    janus.human_decision(
        decision="proceed_with_known_gap",
        rationale="Example continuation after an unmatched expectation",
        events_file=case_two,
    )
    print("Simulated HUMAN_DECISION written to demo JSONL.")
    print(f"Demo files: {run_directory.relative_to(output_root.parent).as_posix()}")


if __name__ == "__main__":
    main()
