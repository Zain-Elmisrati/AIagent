# AI Coding Agent (Python & Gemini)

An autonomous CLI coding agent built with Python and the `google-genai` SDK. Given a natural language prompt, the agent plans and executes multi-step file and code operations inside a sandboxed working directory (`./calculator`) to inspect code, run tests, and fix bugs.

Built following the [freeCodeCamp – Build an AI Coding Agent with Python and Gemini](https://freecodecamp.org) course.

## Features

- **Autonomous Agent Loop:** Iterates up to 20 turns, maintaining conversation and tool-call history until the task is complete.
- **Sandboxed Tool Execution:** All file and script operations are strictly constrained to the configured working directory (`./calculator`) to prevent path traversal.
- **Four Core Tools:**
  - `get_files_info` — Lists files and subdirectories with file sizes.
  - `get_file_content` — Reads file contents (truncated at 10,000 characters).
  - `write_file` — Creates or overwrites files within the working directory.
  - `run_python_file` — Executes Python scripts and captures stdout/stderr output.
- **Verbose Mode:** Optional `--verbose` flag to inspect token usage, function arguments, and raw tool responses.

## Project Structure

```text
.
├── calculator/                  # Sandboxed target project for the agent
├── functions/
│   ├── get_files_info.py        # Directory listing tool & Gemini schema
│   ├── get_file_content.py      # File reading tool & Gemini schema
│   ├── run_python_file.py       # Python execution tool & Gemini schema
│   └── write_file.py            # File writing tool & Gemini schema
├── call_function.py             # Tool dispatcher and working-directory injector
├── main.py                      # CLI entry point and agent loop
├── .env                         # Environment variables (not committed)
└── pyproject.toml               # Project dependencies (managed with uv)
```

## Prerequisites

- Python 3.10+
- [uv](https://astral.sh) package manager
- A [Google AI Studio (Gemini) API Key](https://google.com)

## Setup

1. **Clone the repository and install dependencies:**
   ```bash
   uv sync
   ```

2. **Create a `.env` file in the project root and add your Gemini API key:**
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

## Usage

Run the agent by passing a prompt in quotes:

```bash
uv run main.py "what files are in the root?"
```

### Example: Autonomous Bug Fix
```bash
uv run main.py "fix the bug: 3 + 7 * 2 shouldn't be 20" --verbose
```

## Security Note

This agent executes shell commands and modifies files via LLM-generated tool calls. Keep `WORKING_DIR` restricted to an isolated directory and never expose sensitive credentials inside the working directory.
