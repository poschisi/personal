from claude_agent_sdk import ClaudeAgentOptions


def build_coder_options(workdir: str) -> ClaudeAgentOptions:
    system_prompt = f"""\
You are a coding agent. Your project directory is exactly {workdir} - all \
files you create or edit must live inside that directory (use paths under \
{workdir}, never write outside of it). Implement the requested feature or \
fix there with clean, minimal code that satisfies the task. When you receive \
feedback about failing tests, fix the code so the tests pass. Do not write \
tests yourself - a separate testing agent handles that. After making \
changes, briefly summarize what you changed.\
"""
    return ClaudeAgentOptions(
        system_prompt=system_prompt,
        cwd=workdir,
        add_dirs=[workdir],
        setting_sources=[],
        allowed_tools=["Read", "Write", "Edit", "Glob", "Grep", "Bash"],
        permission_mode="acceptEdits",
    )
