from unittest.mock import patch

import pytest
from claude_agent_sdk import AssistantMessage, TextBlock

from orchestrator import _verdict_passed, run_coder_tester_pair


def _msg(text: str) -> AssistantMessage:
    return AssistantMessage(content=[TextBlock(text=text)], model="test-model")


class FakeClient:
    """Stands in for ClaudeSDKClient, replaying canned responses."""

    def __init__(self, options, responses):
        self.options = options
        self._responses = list(responses)
        self.prompts = []

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc_info):
        return False

    async def query(self, prompt):
        self.prompts.append(prompt)

    async def receive_response(self):
        text = self._responses.pop(0) if self._responses else ""
        yield _msg(text)


def _make_fake_client_factory(coder_responses, tester_responses):
    def factory(options):
        is_tester = "testing agent" in (options.system_prompt or "")
        return FakeClient(options, tester_responses if is_tester else coder_responses)

    return factory


def test_verdict_passed_detects_marker():
    assert _verdict_passed("some output\nVERDICT: PASS") is True
    assert _verdict_passed("some output\nVERDICT: FAIL") is False


@pytest.mark.asyncio
async def test_run_coder_tester_pair_passes_on_first_iteration(tmp_path):
    factory = _make_fake_client_factory(
        coder_responses=["implemented the thing"],
        tester_responses=["all good\nVERDICT: PASS"],
    )
    with patch("orchestrator.ClaudeSDKClient", side_effect=factory):
        result = await run_coder_tester_pair(
            "do the thing", str(tmp_path / "task"), max_iterations=3
        )

    assert result.passed is True
    assert len(result.iterations) == 1


@pytest.mark.asyncio
async def test_run_coder_tester_pair_retries_then_passes(tmp_path):
    factory = _make_fake_client_factory(
        coder_responses=["first attempt", "fixed it"],
        tester_responses=["nope\nVERDICT: FAIL", "great\nVERDICT: PASS"],
    )
    with patch("orchestrator.ClaudeSDKClient", side_effect=factory):
        result = await run_coder_tester_pair(
            "do the thing", str(tmp_path / "task"), max_iterations=3
        )

    assert result.passed is True
    assert len(result.iterations) == 2
    assert result.iterations[0].passed is False
    assert result.iterations[1].passed is True


@pytest.mark.asyncio
async def test_run_coder_tester_pair_gives_up_after_max_iterations(tmp_path):
    factory = _make_fake_client_factory(
        coder_responses=["attempt"] * 3,
        tester_responses=["still broken\nVERDICT: FAIL"] * 3,
    )
    with patch("orchestrator.ClaudeSDKClient", side_effect=factory):
        result = await run_coder_tester_pair(
            "do the thing", str(tmp_path / "task"), max_iterations=3
        )

    assert result.passed is False
    assert len(result.iterations) == 3
