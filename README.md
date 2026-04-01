# Cache-Augmented Generation (CAG) with Gemini

A Streamlit application that combines:

- Response caching for speed and lower API usage
- Document retrieval for better context-aware answers
- Gemini model integration for final generation

The result is a simple local app that feels fast on repeated queries and remains useful for document-based Q&A.

## Features

- Cache-first pipeline to avoid duplicate LLM calls
- Document loader for text files in the local data folder
- Retrieval-augmented generation flow (RAG + cache)
- Streamlit interface with query input and response source indicators

## Project Layout

```text
CAG/
├── app.py
├── requirements.txt
├── .env
├── data/
│   └── documents/
│       ├── cloud_computing.txt
│       ├── machine_learning.txt
│       └── python_guide.txt
└── src/
		├── app/
		├── cache/
		├── config/
		├── documents/
		├── llm/
		├── pipelines/
		└── utils/
```

## Prerequisites

- Python 3.10+
- A Google API key with Gemini access

## Quick Start

1. Create and activate a virtual environment.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies.

```powershell
pip install -r requirements.txt
```

3. Add environment variables in .env.

```env
GOOGLE_API_KEY=your_google_api_key_here
```

4. Run the app.

```powershell
python -m streamlit run app.py
```

5. Open the app in your browser.

```text
http://localhost:8501
```

## How the Pipeline Works

1. Receive user query from Streamlit UI.
2. Compute a stable hash key for the query.
3. Check cache for a stored answer.
4. If cache miss, retrieve relevant document context.
5. Send enriched prompt to Gemini.
6. Save response to cache and return it.

## Add Your Own Documents

Place .txt files in:

- data/documents/

These files are loaded and used during retrieval for context-aware responses.

## Troubleshooting

- 404 model errors from embeddings:
	- Your configured embedding model may be unavailable for the API version in use.
	- Update model configuration in the LLM/retrieval layer to a currently supported embedding model.
- Empty document list in sidebar:
	- Confirm files exist under data/documents/ and are plain text.
- API key errors:
	- Check .env and ensure GOOGLE_API_KEY is valid and active.

## Tech Stack

- Streamlit
- Google Gemini API
- LangChain ecosystem utilities
- Local file-based cache
