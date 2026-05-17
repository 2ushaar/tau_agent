# tau_agent

A simple AI coding agent powered by the Gemini API. It can read, write, and execute files in a working directory based on natural language prompts.

## Features

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

## Requirements

- Python >= 3.13
- A [Gemini API key](https://aistudio.google.com/app/apikey)

## Setup

1. Clone the repo and install dependencies using [uv](https://github.com/astral-sh/uv):
   ```bash
   uv sync
   ```

2. Create a `.env` file with your API key:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

## Usage

```bash
uv run main.py "your prompt here"
```

Add `--verbose` for detailed token usage and function call output:

```bash
uv run main.py "your prompt here" --verbose
```

## Examples

```bash
uv run main.py "list all python files in the project"
uv run main.py "read the contents of main.py"
uv run main.py "run calculator/calculator.py with args 2 + 3"
```
