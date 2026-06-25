import asyncio
import os
from dataclasses import dataclass, field

from claude_agent_sdk import AssistantMessage, ClaudeSDKClient, TextBlock

from agents.coder import build_coder_options
from agents.tester import build_tester_options


@dataclass
class IterationLog:
    iteration: int
    coder_summary: str
    tester_report: str
    passed: bool


@dataclass
class TaskResult:
    task: str
    workdir: str
    passed: bool
    iterations: list = field(default_factory=list)


async def _collect_text(client: ClaudeSDKClient) -> str:
    chunks = []
    async for message in client.receive_response():
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    chunks.append(block.text)
    return "\n".join(chunks)


def _verdict_passed(tester_report: str) -> bool:
    return "VERDICT: PASS" in tester_report


async def run_coder_tester_pair(
    task: str, workdir: str, max_iterations: int = 5
) -> TaskResult:
    workdir = os.path.abspath(workdir)
    os.makedirs(workdir, exist_ok=True)
    result = TaskResult(task=task, workdir=workdir, passed=False)

    async with ClaudeSDKClient(options=build_coder_options(workdir)) as coder, \
            ClaudeSDKClient(options=build_tester_options(workdir)) as tester:

        coder_prompt = f"Implement the following task:\n\n{task}"

        for iteration in range(1, max_iterations + 1):
            await coder.query(coder_prompt)
            coder_summary = await _collect_text(coder)

            tester_prompt = (
                f"Write/update and run tests for this task, then verify the "
                f"current implementation against it:\n\n{task}\n\n"
                f"The coding agent just reported:\n{coder_summary}"
            )
            await tester.query(tester_prompt)
            tester_report = await _collect_text(tester)

            passed = _verdict_passed(tester_report)
            result.iterations.append(
                IterationLog(iteration, coder_summary, tester_report, passed)
            )

            if passed:
                result.passed = True
                break

            coder_prompt = (
                f"The testing agent reported failures. Fix the code.\n\n"
                f"{tester_report}"
            )

    return result


async def run_many(tasks: dict, max_iterations: int = 5) -> list:
    """Run multiple coder/tester pairs concurrently.

    `tasks` maps a workdir path to a task description.
    """
    coros = [
        run_coder_tester_pair(task, workdir, max_iterations)
        for workdir, task in tasks.items()
    ]
    return await asyncio.gather(*coros)
