import argparse
import asyncio
import re

from orchestrator import run_many


def _slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:40] or "task"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run coding and testing agents in parallel on one or more tasks."
    )
    parser.add_argument(
        "task",
        nargs="+",
        help="Task description. Pass multiple to run them as parallel coder/tester pairs.",
    )
    parser.add_argument(
        "--workspace-root",
        default="workspaces",
        help="Directory under which each task gets its own working directory.",
    )
    parser.add_argument(
        "--max-iterations",
        type=int,
        default=5,
        help="Max coder/tester round-trips per task before giving up.",
    )
    args = parser.parse_args()

    tasks = {
        f"{args.workspace_root}/{_slugify(task)}": task for task in args.task
    }

    results = asyncio.run(run_many(tasks, max_iterations=args.max_iterations))

    for result in results:
        status = "PASSED" if result.passed else "FAILED"
        print(f"\n=== [{status}] {result.task} ({result.workdir}) ===")
        print(f"Iterations: {len(result.iterations)}")


if __name__ == "__main__":
    main()
