import argparse
import json
import time
from datetime import datetime
from pathlib import Path

from agent.loop import MAX_STEPS, run_agent
from baseline import one_shot_answer


def save_trace(trace_data: dict) -> Path:
    """Persist execution trace JSON into traces/trace_YYYYMMDD_HHMMSS.json."""
    traces_dir = Path("traces")
    traces_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = traces_dir / f"trace_{timestamp}.json"
    path.write_text(json.dumps(trace_data, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Manual Observe-Reason-Act-Evaluate AI agent CLI"
    )
    parser.add_argument("goal", type=str, help="User goal or question")
    parser.add_argument(
        "--mode",
        choices=["agent", "oneshot"],
        default="agent",
        help="Execution mode: agent (loop with tools) or oneshot (baseline)",
    )
    parser.add_argument(
        "--max-steps",
        type=int,
        default=MAX_STEPS,
        help=f"Maximum loop steps (default: {MAX_STEPS})",
    )
    args = parser.parse_args()

    start_time = time.perf_counter()

    if args.mode == "oneshot":
        answer = one_shot_answer(args.goal)
        elapsed = time.perf_counter() - start_time
        print("\n=== ONE-SHOT ANSWER ===")
        print(answer)
        trace_path = save_trace(
            {
                "mode": "oneshot",
                "goal": args.goal,
                "final_answer": answer,
                "steps": 1,
                "llm_calls": 1,
                "stop_reason": "oneshot",
                "elapsed_sec": round(elapsed, 4),
            }
        )
        print("\n=== STATS ===")
        print(f"Steps: 1 | LLM calls: 1 | Stop reason: oneshot | Time: {elapsed:.2f}s")
        print(f"Trace saved: {trace_path}")
        return

    state = run_agent(args.goal, max_steps=args.max_steps)
    elapsed = time.perf_counter() - start_time

    print("\n=== FINAL ANSWER ===")
    print(state.final_answer or "(no final answer reached)")

    trace_path = save_trace(
        {
            "mode": "agent",
            "goal": state.goal,
            "final_answer": state.final_answer,
            "steps": state.step,
            "llm_calls": state.llm_calls,
            "stop_reason": state.stop_reason,
            "elapsed_sec": round(elapsed, 4),
            "trace": state.trace,
        }
    )

    print("\n=== STATS ===")
    print(
        f"Steps: {state.step} | LLM calls: {state.llm_calls} | "
        f"Stop reason: {state.stop_reason} | Time: {elapsed:.2f}s"
    )
    print(f"Trace saved: {trace_path}")


if __name__ == "__main__":
    main()
