Let’s walk through this line-by-line in plain English. Think of this script as a tiny “RAG” app: it reads your PDFs, chops them into chunks, stores them in a vector database (Chroma) using embeddings, and then answers a question by retrieving the most relevant chunks and letting a local LLM (via Ollama) compose the answer.

# What this program does (big picture)

1. **Load PDFs** you point it at.
2. **Split** pages into overlapping text chunks.
3. **Embed** each chunk into vectors and **store** them in **Chroma** on disk (so it persists).
4. **Ask a question**. It rewrites your question into five variations, retrieves matching chunks, and **feeds those chunks to an LLM** (llama3.2) to produce a concise answer.

---

# Key pieces you’ll see

* **Embeddings**: Convert text into numbers (vectors) that capture meaning. (`OllamaEmbeddings` with model `nomic-embed-text`)
* **Vector store (Chroma)**: Database that stores those vectors and can search by similarity.
* **Retriever**: Given a question, fetch relevant chunks from Chroma. Here it uses **MultiQueryRetriever** (5 variations of your question → better recall).
* **LLM**: The chat model (`llama3.2` via Ollama) that writes the final answer, but **only** using retrieved context.

---

# Imports & configuration

* Standard libs: `os`, `glob` (expand `*.pdf`), `shutil` (delete dirs), `hashlib` (make IDs), `logging`, `argparse`.
* LangChain bits:

  * Load PDFs: `PyPDFLoader`
  * Split text: `RecursiveCharacterTextSplitter`
  * Vector DB: `Chroma`
  * Ollama integration: `OllamaEmbeddings`, `ChatOllama`
  * Chain plumbing: `StrOutputParser`, `RunnablePassthrough`, `RunnableLambda`, `ChatPromptTemplate`, `MessagesPlaceholder`
  * Multi-query retriever: `MultiQueryRetriever`
  * `Document` type

Defaults:

```python
MODEL_NAME = "llama3.2"
EMBEDDING_MODEL = "nomic-embed-text"
PERSIST_DIR = "./.chroma/simple-rag"  # where Chroma saves to disk
```

---

# Helpers (small utility functions)

### `resolve_input_paths(inputs)`

* Expands globs like `./knowledge-store/*.pdf`.
* Keeps only real files that end with `.pdf`.
* Returns a stable list without duplicates.

### `pull_model_if_needed(name)`

* Calls `ollama.pull(name)` so the model is present locally.
* If it fails, it logs a warning (your app still might run if the model’s already there).

### `chunk_id(d: Document)`

* Makes a **stable unique ID** for each chunk:

  * `source` (file path) + `page number` + **short SHA-1** of the chunk text.
* These IDs let us **deduplicate** later.

---

# Ingest & index

### `ingest_pdfs(paths)`

* For each file:

  * `PyPDFLoader(p).load()` returns one `Document` per page with metadata like `{"source": path, "page": n}`.
* Logs how many pages were loaded across all PDFs.

### `split_documents(documents)`

* Uses `RecursiveCharacterTextSplitter(chunk_size=1200, chunk_overlap=300)`.
* **Why overlap?** It helps preserve context across chunk boundaries.

### `open_or_create_chroma(embeddings)`

* Connects to (or creates) a **Chroma** collection on disk at `PERSIST_DIR` using the embedding function you gave it.

### `get_existing_ids(vector_db, ids, batch=500)`

* Dips into the **low-level** Chroma collection (`vector_db._collection`) to **ask which of your proposed IDs already exist**.
* Batching avoids huge `get` calls.

### `add_chunks_dedup(vector_db, chunks)`

* Builds IDs for all chunks with `chunk_id(...)`.
* Asks Chroma which of those IDs are already there.
* Adds **only the new ones** (`vector_db.add_documents(..., ids=...)`) and then `vector_db.persist()` to save.
* Logs “Added X new chunks (skipped Y duplicates).”

### `purge_source(vector_db, source_path)`

* Deletes **all chunks that came from one PDF** (useful for reindexing a single file).
* It tries multiple path forms (normalized path, absolute, basename, forward-slash variant) because metadata might store any of those.
* If nothing is deleted, it samples the collection and logs what `source` values it can see to help you figure out the right key.

> Note: Accessing `vector_db._collection` is a “private” API. It works, but future Chroma updates could change that.

---

# Retrieval & QA chain

### `create_retriever(vector_db, llm)`

* Makes a prompt that asks the LLM to **rewrite your question into exactly 5 search queries** (just the lines, no bullets).
* `MultiQueryRetriever.from_llm(...)`:

  * For each of the 5 rewrites, it queries Chroma (`k=4` each).
  * Unions the results to get broader coverage.
* Returns a retriever object.

### `_format_docs(docs)`

* Turns retrieved `Document`s into a single string:

  * Adds a header like `[source: PlantUml-01.pdf p.3]`
  * Then the text.
  * Separates chunks with `---`.

### `create_chain(retriever, llm)`

* Builds the RAG pipeline:

  1. **System instruction**: “Be concise; only answer from provided context; otherwise say you don’t know.”
  2. **Human template**:

     ```
     Context:
     {context}

     User question: {question}
     ```
  3. **Inputs wired up with runnables**:

     * `"context": retriever | RunnableLambda(_format_docs)`
       (first retrieve, then format)
     * `"question": RunnablePassthrough()`
       (passes the original question through)
     * `"scratch": RunnableLambda(lambda _: [])`
       (empty placeholder list to satisfy the chat template)
  4. Pipe into `prompt` → `llm` → `StrOutputParser()` (to get a plain string back).
* Returns the assembled chain.

---

# The `main()` function (program entry point)

1. **Parse CLI args** with `argparse`:

   * `--docs`: one or more files or globs (defaults to two example PDFs).
   * `--reindex`: specific PDFs to purge then re-add.
   * `--rebuild`: delete the **entire** Chroma folder and start fresh.
   * `--ask`: the question to answer after indexing.
   * `--temperature`: randomness for the LLM (0.2 = fairly focused).
   * `--num_ctx`: context window size for the LLM (how much text it can consider).
2. **Resolve paths** with `resolve_input_paths()` for both `--docs` and `--reindex`.
3. If `--rebuild`, **delete** `PERSIST_DIR` to start clean.
4. **Ensure models** are present: `pull_model_if_needed(EMBEDDING_MODEL)` and `pull_model_if_needed(MODEL_NAME)`.
5. **Create embeddings** and **open Chroma**:

   ```python
   embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL)
   vector_db = open_or_create_chroma(embeddings)
   ```
6. If `--reindex` targets were given, **purge** those sources from Chroma first.
7. **Ingest PDFs** → **split into chunks** → **add with dedup**.
8. **Create the LLM**:

   ```python
   llm = ChatOllama(model=MODEL_NAME, temperature=args.temperature, num_ctx=args.num_ctx)
   ```
9. **Create retriever and chain**:

   ```python
   retriever = create_retriever(vector_db, llm)
   chain = create_chain(retriever, llm)
   ```
10. **Run the query** and print the answer:

    ```python
    print(chain.invoke(args.ask))
    ```

---

# How to run it

From your virtualenv or terminal (with Ollama running):

```bash
python iconix.py --docs "./knowledge-store/*.pdf" --ask "Explain sequence diagram lifelines"
```

Rebuild everything:

```bash
python iconix.py --rebuild --docs "./knowledge-store/*.pdf" --ask "Key sequence diagram notations"
```

Reindex only a single file that changed:

```bash
python iconix.py --reindex "./knowledge-store/PlantUml-01.pdf" --ask "How do I model loops?"
```

---

# Common gotchas (and fixes)

* **Ollama not running** → Start it first, or `ollama serve` (Windows installer runs a service).
* **Models missing** → The script tries `ollama pull`, but if that fails, pull manually:

  * `ollama pull llama3.2`
  * `ollama pull nomic-embed-text`
* **No PDFs found** → Check your `--docs` pattern and paths (Windows backslashes vs slashes).
* **Chroma permissions/lock** → If things get weird, try `--rebuild`.
* **Context too small** → Increase `--num_ctx` (if your model supports it).

---

# Why certain choices were made

* **Stable IDs with SHA-1**: lets you re-run without re-adding the same text.
* **Overlap in splitting**: preserves meaning across chunk boundaries.
* **MultiQueryRetriever (5 rewrites)**: improves recall when your original wording misses synonyms.
* **Persisted Chroma**: you don’t need to re-embed every run.

If you want, I can annotate this file with inline comments or tailor chunk sizes/`k` values for your PDFs.

# What happens to PDF Images?

Images in PDF documents are ignored**. Here's what happens:

## Image Handling in the Current Implementation

The code uses **`PyPDFLoader`** from LangChain to load PDF files:

````python
def ingest_pdfs(paths: List[str]) -> List[Document]:
    for p in paths:
        loader = PyPDFLoader(p)
        docs = loader.load()  # each page gets metadata={"source": path, "page": n}
````

### What PyPDFLoader Does
- **Text extraction only**: It extracts text content from each PDF page
- **Images are skipped**: No image data is captured or processed
- **Text-based chunks**: The resulting documents only contain the textual content, which gets split into 1200-character chunks

### Why Images Are Ignored
1. **Vector embeddings**: The system uses `nomic-embed-text` embeddings, which only work with text
2. **Text splitter**: The `RecursiveCharacterTextSplitter` operates on text content only
3. **No multimodal support**: The current LLM (`llama3.2`) and retrieval pipeline aren't set up for image understanding

## Potential Solutions

If you need to handle images, you'd need to modify the system:

### Option 1: Extract Text from Images (OCR)
````python
# Add OCR capability to extract text from images
from PIL import Image
import pytesseract

# Process images within PDFs and extract text
````

### Option 2: Multimodal Embeddings
````python
# Use multimodal embeddings that can handle both text and images
# Switch to a model like CLIP or similar
````

### Option 3: Image Description
````python
# Use a vision model to generate text descriptions of images
# Then embed those descriptions as additional context
````

Currently, any diagrams, charts, or images in your PDFs that contain important information will be completely missed by the RAG system.