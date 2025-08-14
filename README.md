# Local RAG with Ollama + LangChain + Chroma + Gradio UI

A minimal Retrieval-Augmented Generation (RAG) pipeline that:

* Loads one or more PDF and Markdown documents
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
# Index specific files (PDFs and/or Markdown) and ask a question
python .\iconix.py --docs .\knowledge-store\Iconix-01.pdf .\knowledge-store\PlantUml-01.pdf .\docs\how-it-works.md --ask "What is a robustness diagram?"

# Use wildcards for PDFs and Markdown
python .\iconix.py --docs ".\knowledge-store\*.pdf" ".\knowledge-store\*.md" --ask "Summarize PlantUML"

# Reindex a specific file after changes (PDF or Markdown)
python .\iconix.py --reindex .\knowledge-store\PlantUml-01.pdf --docs .\knowledge-store\PlantUml-01.pdf --ask "Key sequence diagram notations?"
# or
python .\iconix.py --reindex .\knowledge-store\notes.md --docs .\knowledge-store\notes.md --ask "What changed in the notes?"

# Full rebuild from scratch
python .\iconix.py --rebuild --docs ".\knowledge-store\*.pdf" ".\knowledge-store\*.md" --ask "Give an example PlantUML diagram for customer CRUD operations"
```

### UI Mode (interactive Gradio interface)

```powershell
# Launch the Gradio app (default host: 0.0.0.0, port: 7860)
python .\iconix.py --docs ".\knowledge-store\*.pdf" ".\knowledge-store\*.md" --ui

# Rebuild index and launch UI
python .\iconix.py --rebuild --docs ".\knowledge-store\*.pdf" ".\knowledge-store\*.md" --ui

### Markdown support

The script now ingests `.md` and `.markdown` files (via LangChain's `TextLoader`) alongside PDFs. Each Markdown file is treated as a single document and split into chunks using the same splitter as PDFs. Use file paths or globs like `".\knowledge-store\*.md"`.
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

