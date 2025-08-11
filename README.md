# Local RAG with Ollama + LangChain + Chroma + Gradio UI

A minimal Retrieval-Augmented Generation (RAG) pipeline that:

* Loads one or more PDF documents
* Indexes them into a Chroma vector store using Ollama embeddings
* Answers questions using a local LLM (e.g., `llama3.2`) via LangChain
* Supports **CLI mode** and **interactive Gradio UI mode**
* Avoids duplicate chunks on re-runs
* Supports targeted reindexing and full rebuilds

---

## Dependencies

All dependencies are in your `requirements.txt`. Install them after activating your virtual environment:

```powershell
pip install -r requirements.txt
```

---

## Setup

1. **Create and activate the virtual environment**

```powershell
python -m venv venv
venv\Scripts\activate
```

All dependencies are in your `requirements.txt`. Install them after activating your virtual environment:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

2. **Ensure Ollama is installed and running**

   ```powershell
   ollama pull llama3.2
   ollama run llama3.2 "Say 'ready'"

   ollama pull nomic-embed-text
   ```

---

## Running the script

### CLI Mode (original behavior)

```powershell
# Index specific PDFs and ask a question
python .\iconix.py --docs .\knowledge-store\Iconix-01.pdf .\knowledge-store\PlantUml-01.pdf --ask "What is a robustness diagram?"

# Use a wildcard for all PDFs
python .\iconix.py --docs ".\knowledge-store\*.pdf" --ask "Summarize PlantUML"

# Reindex a specific file after changes
python .\iconix.py --reindex .\knowledge-store\PlantUml-01.pdf --docs .\knowledge-store\PlantUml-01.pdf --ask "Key sequence diagram notations?"

# Full rebuild from scratch
python .\iconix.py --rebuild --docs ".\knowledge-store\*.pdf" --ask "Give an example PlantUML diagram for customer CRUD operations"
```

### UI Mode (interactive Gradio interface)

```powershell
# Launch the Gradio app (default host: 0.0.0.0, port: 7860)
python .\iconix.py --docs ".\knowledge-store\*.pdf" --ui

# Rebuild index and launch UI
python .\iconix.py --rebuild --docs ".\knowledge-store\*.pdf" --ui
```

Open the browser at: [http://localhost:7860](http://localhost:7860)

---

## Teardown and Re-install

Use the included PowerShell script to completely reset the Python environment and reinstall from `requirements.txt`:

```powershell
.\clean-env-install.ps1
```

This script:

* Deletes the existing virtual environment
* Recreates it
* Upgrades pip
* Installs dependencies from `requirements.txt`

---

## Tweaks

### Managing telemetry and console warnings

Disable Chroma telemetry (to silence `capture()` errors):

```powershell
$env:CHROMA_TELEMETRY = "false"
```

Or via Python:

```python
from chromadb.config import Settings
Chroma(..., client_settings=Settings(anonymized_telemetry=False))
```

### Applicable Chroma config settings

* `persist_directory` is set when creating `Chroma` to enable automatic persistence
* Stable chunk IDs avoid re-embedding unchanged text
* Purge specific documents before re-ingesting with `--reindex`

### Logging levels

```python
import logging
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("chromadb").setLevel(logging.WARNING)
logging.getLogger("langchain").setLevel(logging.WARNING)
```

