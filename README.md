# Multi-Model Comparison Tool

Compare responses from multiple LLMs through OpenRouter in one place. This project includes:

- a CLI script that asks the same question to several models and prints latency and estimated cost
- a Streamlit web app for side-by-side comparison in the browser

## Features

- Query 4 models with the same prompt
- Measure response latency
- Estimate token-based cost
- Continue running even if one model fails
- Keep API keys outside the codebase with `.env`

## Models Included

- `meta-llama/llama-3.1-8b-instruct`
- `qwen/qwen-2.5-7b-instruct`
- `qwen/qwen-2.5-72b-instruct`
- `google/gemini-2.5-flash-lite`

## Project Files

- [main.py](/C:/Users/P%20SRIHARSHITHA/OneDrive/Desktop/multimodelai/main.py) runs a fixed prompt comparison in the terminal
- [app.py](/C:/Users/P%20SRIHARSHITHA/OneDrive/Desktop/multimodelai/app.py) provides the Streamlit UI
- [requirements.txt](/C:/Users/P%20SRIHARSHITHA/OneDrive/Desktop/multimodelai/requirements.txt) lists Python dependencies
- [spec.md](/C:/Users/P%20SRIHARSHITHA/OneDrive/Desktop/multimodelai/spec.md) contains the original project spec

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
```

## Run The CLI Version

```bash
python main.py
```

This sends the hardcoded question in `main.py` to each configured model and prints a table with:

- answer preview
- latency
- estimated cost

## Run The Streamlit App

```bash
streamlit run app.py
```

Then open the local Streamlit URL shown in the terminal.

## Notes

- Pricing in the code is illustrative and should be reviewed if OpenRouter rates change.
- The app expects the OpenRouter-compatible API format exposed through the `openai` Python package.
- `.env`, `.venv/`, and Python cache files are already ignored by git.
