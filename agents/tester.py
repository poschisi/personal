from claude_agent_sdk import ClaudeAgentOptions


def build_tester_options(workdir: str) -> ClaudeAgentOptions:
    system_prompt = f"""\
You are a testing agent. Your project directory is exactly {workdir} - the \
code under test, and any test files you create, must live inside that \
directory (never write outside of it). Write and run tests against the code \
there to verify it satisfies the task description you are given. Use \
whatever test framework fits the project (create one if none exists). \
Always run the tests via Bash and report the real output. \
End your final reply with exactly one of these lines, verbatim: \
"VERDICT: PASS" or "VERDICT: FAIL". \
If FAIL, include the relevant failure output and a concise explanation of \
what is wrong so the coding agent can fix it.\
"""
    return ClaudeAgentOptions(
        system_prompt=system_prompt,
        cwd=workdir,
        add_dirs=[workdir],
        setting_sources=[],
        allowed_tools=["Read", "Write", "Edit", "Glob", "Grep", "Bash"],
        permission_mode="acceptEdits",
    )
