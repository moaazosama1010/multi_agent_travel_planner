# Multi-Agent Travel Planner

A Python project that creates a draft travel plan by coordinating a set of role-specific AI agents. The workflow collects local sample place data and relevant guide text, asks an LLM to analyze the budget, builds an itinerary, suggests activities, reviews the result, and saves Markdown and JSON reports.

> **Project status:** learning/portfolio project. The included place costs are illustrative sample values, not live prices. The application does not book flights, hotels, or activities.

## What it does

1. Loads destination and activity records from `data/travel_places.csv`.
2. Reads a small included travel guide, or an optional PDF supplied in the interface.
3. Retrieves relevant guide passages using TF-IDF and cosine similarity.
4. Runs four LLM-backed specialist roles: budget, itinerary, recommendations, and evaluation. Data retrieval is handled by a regular Python component.
5. Coordinates the workflow sequentially and passes each result to the next stage.
6. Saves the final result as Markdown and JSON under `outputs/`.

## Architecture

```text
User input
   |
   v
Data loading (CSV + guide/PDF)
   |
   v
TF-IDF retrieval
   |
   v
Budget Agent -> Itinerary Agent -> Recommendation Agent -> Evaluator Agent
   |
   v
Orchestrator collects the results
   |
   v
Markdown + JSON reports
```

The agents are separate role-specific calls that use the same configured Groq model. They are not independent models, and the current workflow is sequential rather than parallel. The evaluator returns a review; it does not automatically rerun the plan.

## Requirements

- Python 3.10 or newer
- A Groq API key
- Internet access when calling the LLM API

## Run locally

```bash
python -m venv .venv
```

Activate the environment, then install dependencies:

```bash
pip install -r requirements.txt
```

Set the API key as an environment variable. For example, on macOS/Linux:

```bash
export GROQ_API_KEY="your_key"
export GROQ_MODEL="openai/gpt-oss-20b"
python app.py
```

On Windows PowerShell:

```powershell
$env:GROQ_API_KEY="your_key"
$env:GROQ_MODEL="openai/gpt-oss-20b"
python app.py
```

Open the local Gradio URL printed in the terminal. The model name can be changed with `GROQ_MODEL` if it is unavailable in your Groq account.

## Run the tests

The tests cover local data loading, text chunking, retrieval, and report generation. They do not call the LLM API.

```bash
python -m unittest discover -s tests -v
```

## Repository structure

```text
multi-agent-travel-planner/
├── app.py
├── data/
│   ├── travel_guide.txt
│   └── travel_places.csv
├── outputs/
├── src/
│   ├── agents.py
│   ├── config.py
│   ├── data_loader.py
│   ├── llm_client.py
│   ├── orchestrator.py
│   ├── reporting.py
│   └── retrieval.py
├── tests/
│   └── test_core.py
├── .env.example
├── .gitignore
└── requirements.txt
```

## Current limitations

- The CSV contains a small sample dataset for Istanbul, Paris, and Dubai; it is not connected to a live travel provider.
- The cost figures are illustrative and should not be used as a real budget quote.
- PDF retrieval uses TF-IDF rather than embedding-based semantic search or a vector database.
- The agent workflow is sequential and uses one LLM model for all roles.
- The evaluator provides feedback but does not automatically repair or regenerate a plan.
- The generated itinerary may contain model errors. Verify locations, schedules, safety information, and costs independently before travel.
- Reports are saved locally; no email, booking, or external transaction is performed.

## Possible next improvements

- Add unit and integration tests for agent responses and API failures.
- Add structured response validation and retry handling.
- Add a live, trusted travel data source with clear attribution.
- Compare TF-IDF retrieval with embedding-based retrieval and reranking.
- Add an evaluator-driven revision step and measure output quality.

## Author

Add your name and contact links here before publishing the repository.
