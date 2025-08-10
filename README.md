# Local RAG with Ollama + LangChain + Chroma

A minimal Retrieval-Augmented Generation (RAG) pipeline that loads PDF documents, indexes them into a Chroma vector store with Ollama embeddings, and answers questions using a local LLM (e.g., `llama3.2`) via LangChain.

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

3. **Run the script**

   ```powershell
   python .\iconix.py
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
* Manual `.persist()` is no longer needed in Chroma `0.4.x+`.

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

* **Citations**: Include source document references in responses.
* **Retriever tuning**: Experiment with higher `k` values or rerankers for improved context quality.
* **Prompt refinement**: Adjust multi-query prompt to remove numbering/preamble for cleaner retrieval queries.
* **CLI tooling**: Add a separate `query.py` to allow multiple queries without re-ingesting documents.
* **Loader flexibility**: Switch between `PyPDFLoader` (lightweight) and `UnstructuredPDFLoader` (rich parsing) as needed.

---

Do you want me to also give you a **multi-query prompt refinement snippet** here so your retrieval output in logs is cleaner for the README’s example run? That would make the example output in the README much nicer.
