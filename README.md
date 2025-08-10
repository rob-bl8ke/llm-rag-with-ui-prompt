Here’s your updated README, keeping the same concise style and structure but reflecting the recent **multi-PDF**, **deduplication**, and **CLI** changes:

---

# Local RAG with Ollama + LangChain + Chroma

A minimal Retrieval-Augmented Generation (RAG) pipeline that loads one or more PDF documents, indexes them into a Chroma vector store with Ollama embeddings, and answers questions using a local LLM (e.g., `llama3.2`) via LangChain.
Supports safe re-runs without duplicate chunks, targeted reindexing, and full rebuilds via CLI options.

---

## Setup

1. **Create and activate the virtual environment**

   ```powershell
   python -m venv venv
   venv\Scripts\activate
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

2. **Ensure Ollama is installed and running**

   ```powershell
   ollama pull llama3.2
   ollama run llama3.2 "Say 'ready'"

   ollama pull nomic-embed-text
   ```

3. **Run the script** (examples)

   ```powershell
   # Index specific PDFs and ask a question
   python .\iconix.py --docs .\knowledge-store\Iconix-01.pdf .\knowledge-store\PlantUml-01.pdf --ask "What is a robustness diagram?"

   # Use a wildcard for all PDFs
   python .\iconix.py --docs ".\knowledge-store\*.pdf" --ask "Summarize PlantUML"

   # Reindex a specific file after changes
   python .\iconix.py --reindex .\knowledge-store\PlantUml-01.pdf --docs .\knowledge-store\PlantUml-01.pdf --ask "Key sequence diagram notations?"

   # Full rebuild from scratch
   python .\iconix.py --rebuild --docs ".\knowledge-store\*.pdf" --ask "Can you give me an example in PlantUML depicting some customer CRUD operations?"
   ```

---

## Teardown and Re-install

Use the included PowerShell script to completely reset the Python environment and reinstall from `requirements.txt`:

```powershell
.\clean-env-install.ps1
```

This script:

* Deletes the existing virtual environment.
* Recreates it.
* Upgrades pip.
* Installs dependencies from `requirements.txt`.

---

## Tweaks

### Managing telemetry and console warnings

* Disable Chroma telemetry (to silence `capture()` errors):

  ```powershell
  $env:CHROMA_TELEMETRY = "false"
  ```

  Or via Python:

  ```python
  from chromadb.config import Settings
  Chroma(..., client_settings=Settings(anonymized_telemetry=False))
  ```

### Applicable Chroma config settings

* Set `persist_directory` when creating `Chroma` to enable automatic persistence.
* Use stable IDs to avoid re-embedding unchanged chunks.
* Purge specific documents before re-ingesting with `--reindex`.

### Logging levels

Reduce noise from libraries:

```python
import logging
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("chromadb").setLevel(logging.WARNING)
logging.getLogger("langchain").setLevel(logging.WARNING)
```

---

## Areas for Improvement

* **Citations**: Include file and page references in responses.
* **Retriever tuning**: Experiment with higher `k` values or rerankers for improved context quality.
* **Prompt refinement**: Adjust multi-query prompt for different retrieval behaviors.
* **Batch querying**: Add a `query.py` to allow multiple interactive queries without re-ingesting.
* **Loader flexibility**: Switch between `PyPDFLoader` (lightweight) and `UnstructuredPDFLoader` (rich parsing) as needed.


