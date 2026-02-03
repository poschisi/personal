# CLAUDE.md

> Guidelines and context for AI assistants working in this repository.

## Repository Overview

- **Name:** personal
- **Owner:** poschisi
- **Status:** Newly initialized repository (no application code yet)
- **Primary branch:** `claude/claude-md-ml6n58r3zkzv89va-ZFqf4`

This is a personal project repository that is currently empty and awaiting initial project setup. As files and structure are added, this document should be updated to reflect the evolving codebase.

## Project Structure

```
personal/
├── CLAUDE.md          # This file — AI assistant guidelines
└── .git/              # Git repository metadata
```

No source code, configuration files, build tools, or dependencies have been added yet.

## Development Workflow

### Git Conventions

- **Branching:** Feature branches should use descriptive names prefixed with the feature or fix type (e.g., `feature/add-auth`, `fix/login-bug`).
- **Commits:** Use clear, concise commit messages. Prefer imperative mood (e.g., "Add user authentication" not "Added user authentication").
- **Remote:** `origin` points to `http://127.0.0.1:33419/git/poschisi/personal`.

### Getting Started

Since the repository is empty, the first steps for development are:

1. Define the project's purpose and tech stack
2. Initialize project tooling (e.g., `npm init`, `cargo init`, `go mod init`, etc.)
3. Add a `.gitignore` appropriate for the chosen stack
4. Set up linting, formatting, and testing tools
5. Update this CLAUDE.md with project-specific details

## Conventions for AI Assistants

### General Rules

- **Read before writing.** Always read existing files before proposing changes.
- **Minimal changes.** Only modify what is necessary to accomplish the task. Do not refactor, add comments, or "improve" unrelated code.
- **No over-engineering.** Keep solutions simple and focused on the current requirement.
- **Security first.** Never introduce command injection, XSS, SQL injection, or other OWASP Top 10 vulnerabilities. Never commit secrets, credentials, or `.env` files.
- **Respect existing patterns.** When the codebase establishes a convention, follow it consistently.

### File Operations

- Prefer editing existing files over creating new ones.
- Do not create documentation files (README, CONTRIBUTING, etc.) unless explicitly asked.
- Do not add unnecessary type annotations, docstrings, or comments to code you didn't change.

### Git Operations

- Only commit when explicitly asked.
- Use specific `git add <file>` instead of `git add -A` or `git add .`.
- Never force-push, amend previous commits, or run destructive git commands unless explicitly instructed.
- Never commit files that may contain secrets.

### Testing

- Run existing tests after making changes to verify nothing is broken.
- When adding new functionality, add corresponding tests if a test framework is already configured.
- Do not introduce a testing framework unless asked.

## Tech Stack

_Not yet determined._ Update this section once the project's tech stack is chosen.

## Build & Run

_No build or run commands configured yet._ Update this section when tooling is added.

## Testing

_No test framework configured yet._ Update this section when tests are set up.

## Deployment

_No deployment configuration exists._ Update this section when deployment is set up.

---

**Last updated:** 2026-02-03
