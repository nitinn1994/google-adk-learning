# Google ADK Learning

Hands-on experiments with Google's [Agent Development Kit (ADK)](https://google.github.io/adk-docs/), using a custom OpenAI-compatible model through [LiteLLM](https://docs.litellm.ai/).

## Agents

| Agent | Description |
|-------|-------------|
| [`brainpowa`](brainpowa/agent.py) | A basic `LlmAgent` that acts as a concise general-purpose assistant (output capped at 50 tokens). |
| [`tool_calling_agent`](tool_calling_agent/agent.py) | An `LlmAgent` that uses tools: ADK's built-in `google_search` and a custom `calculate_sum` function. Also contains a stubbed `get_weather` function. |

## Project structure

```
.
├── brainpowa/
│   ├── __init__.py
│   ├── agent.py
│   └── .env            # not committed
└── tool_calling_agent/
    ├── __init__.py
    ├── agent.py
    └── .env            # not committed
```

## Setup

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install google-adk litellm
```

Each agent folder needs its own `.env` file:

```env
CUSTOM_API_BASE_URL=https://your-openai-compatible-endpoint/v1
CUSTOM_API_KEY=your-api-key
CUSTOM_MODEL_NAME=your-model-name
```

The model is called as `openai/<CUSTOM_MODEL_NAME>`, so any OpenAI-compatible endpoint works.

## Running

From the project root:

```bash
# Browser-based dev UI (pick an agent from the dropdown)
adk web

# Or chat in the terminal
adk run brainpowa
```

ADK stores local session state in each agent's `.adk/` folder, which is git-ignored.

## Notes

- `.env` files, `.adk/` session databases and `.venv/` are excluded via `.gitignore`. Never commit API keys.
- ADK looks for a variable named `root_agent` in each agent's `agent.py`.
