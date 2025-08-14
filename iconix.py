import os
import glob
import shutil
import hashlib
import logging
import argparse
from typing import List, Tuple

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma  # UPDATED: use langchain-chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.retrievers.multi_query import MultiQueryRetriever
from langchain_core.documents import Document
import ollama
import gradio as gr

logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s")

# --- Defaults (can be overridden via CLI) ---
DEFAULT_DOCS = [
    "./knowledge-store/Iconix-01.pdf",
    "./knowledge-store/PlantUml-01.pdf",
    "./knowledge-store/*.md",
]
MODEL_NAME = "llama3.2"
EMBEDDING_MODEL = "nomic-embed-text"
VECTOR_STORE_NAME = "simple-rag"
PERSIST_DIR = "./.chroma/simple-rag"


# ---------------------------
# Helpers
# ---------------------------
def resolve_input_paths(inputs: List[str]) -> List[str]:
    """Expand globs & keep unique files in a stable order."""
    seen = set()
    out = []
    supported_extensions = (".pdf", ".md", ".markdown")
    for item in inputs:
        expanded = glob.glob(item) if any(c in item for c in "*?[]") else [item]
        for p in expanded:
            p = os.path.normpath(p)
            if os.path.isfile(p) and p.lower().endswith(supported_extensions) and p not in seen:
                seen.add(p)
                out.append(p)
    return out


def pull_model_if_needed(name: str):
    try:
        logging.info(f"Ensuring model '{name}' is available (ollama pull)…")
        ollama.pull(name)
    except Exception as e:
        logging.warning(f"Could not pull model '{name}' automatically: {e}")


def chunk_id(d: Document) -> str:
    """Stable ID: full source path + page/section + short hash of content."""
    src = d.metadata.get("source", "unknown")
    page = str(d.metadata.get("page", ""))
    h = hashlib.sha1(d.page_content.encode("utf-8")).hexdigest()[:16]
    return f"{src}::p{page}::{h}"


# ---------------------------
# Ingest & Index
# ---------------------------
def ingest_markdown_files(paths: List[str]) -> List[Document]:
    """Load content from multiple markdown files; skip missing ones with a warning."""
    all_docs: List[Document] = []
    for p in paths:
        if not os.path.exists(p):
            logging.warning(f"Markdown file not found (skipping): {p}")
            continue
        try:
            loader = TextLoader(p, encoding="utf-8")
            docs = loader.load()
            # Add page metadata for consistency with PDF format
            for doc in docs:
                doc.metadata["page"] = 0  # Markdown files don't have pages
            logging.info(f"Loaded {len(docs)} document(s) from {os.path.basename(p)}.")
            all_docs.extend(docs)
        except Exception as e:
            logging.warning(f"Failed to load {p}: {e}")
    return all_docs


def ingest_pdfs(paths: List[str]) -> List[Document]:
    """Load pages from multiple PDFs; skip missing ones with a warning."""
    all_docs: List[Document] = []
    for p in paths:
        if not os.path.exists(p):
            logging.warning(f"PDF not found (skipping): {p}")
            continue
        loader = PyPDFLoader(p)
        docs = loader.load()  # each page gets metadata={"source": path, "page": n}
        logging.info(f"Loaded {len(docs)} pages from {os.path.basename(p)}.")
        all_docs.extend(docs)
    if not all_docs:
        logging.error("No PDFs were loaded. Nothing to ingest.")
    else:
        logging.info(f"Total pages loaded across PDFs: {len(all_docs)}")
    return all_docs


def ingest_documents(paths: List[str]) -> List[Document]:
    """Load documents from multiple files (PDFs and markdown); skip missing ones with a warning."""
    all_docs: List[Document] = []
    
    # Separate PDF and markdown files
    pdf_files = [p for p in paths if p.lower().endswith(".pdf")]
    markdown_files = [p for p in paths if p.lower().endswith((".md", ".markdown"))]
    
    # Load PDFs
    if pdf_files:
        pdf_docs = ingest_pdfs(pdf_files)
        all_docs.extend(pdf_docs)
    
    # Load markdown files
    if markdown_files:
        md_docs = ingest_markdown_files(markdown_files)
        all_docs.extend(md_docs)
    
    if not all_docs:
        logging.error("No documents were loaded. Nothing to ingest.")
    else:
        logging.info(f"Total documents loaded: {len(all_docs)} from {len(pdf_files)} PDF(s) and {len(markdown_files)} markdown file(s)")
    
    return all_docs


def split_documents(documents: List[Document]) -> List[Document]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=1200, chunk_overlap=300)
    chunks = splitter.split_documents(documents)
    logging.info(f"Split into {len(chunks)} chunks.")
    return chunks


def open_or_create_chroma(embeddings: OllamaEmbeddings) -> Chroma:
    return Chroma(
        embedding_function=embeddings,
        collection_name=VECTOR_STORE_NAME,
        persist_directory=PERSIST_DIR,
    )


def get_existing_ids(vector_db: Chroma, ids: List[str], batch: int = 500) -> set:
    """Ask the underlying Chroma collection which IDs already exist."""
    existing = set()
    coll = vector_db._collection  # underlying chromadb Collection
    for i in range(0, len(ids), batch):
        got = coll.get(ids=ids[i:i + batch])
        existing.update(got.get("ids", []))
    return existing


def add_chunks_dedup(vector_db: Chroma, chunks: List[Document]) -> Tuple[int, int]:
    """Add only new chunks to Chroma, using stable IDs to avoid duplicates."""
    if not chunks:
        return 0, 0
    ids = [chunk_id(d) for d in chunks]
    existing = get_existing_ids(vector_db, ids)
    to_add_docs, to_add_ids = [], []
    for d, i in zip(chunks, ids):
        if i not in existing:
            to_add_docs.append(d)
            to_add_ids.append(i)
    added = 0
    skipped = len(chunks) - len(to_add_docs)
    if to_add_docs:
        vector_db.add_documents(to_add_docs, ids=to_add_ids)
        # Chroma 0.4+ auto-persists; no explicit persist() needed
        added = len(to_add_docs)
    logging.info(f"Added {added} new chunks (skipped {skipped} duplicates).")
    return added, skipped


def purge_source(vector_db, source_path: str):
    """Remove all chunks that came from a given file (handles path variants)."""
    import os

    coll = vector_db._collection  # low-level chromadb.Collection
    # Try common path representations that may have been stored in metadata
    norm = os.path.normpath(source_path)
    abspath = os.path.abspath(norm)
    basename = os.path.basename(norm)
    norm_fwd = norm.replace("\\", "/")
    abs_fwd = abspath.replace("\\", "/")

    candidates = [norm, abspath, basename, norm_fwd, abs_fwd]

    deleted_total = 0
    for cand in candidates:
        res = coll.get(where={"source": cand})
        ids = res.get("ids") or []
        if ids:
            coll.delete(ids=ids)
            deleted_total += len(ids)

    # Chroma 0.4+ auto-persists; no explicit persist() needed
    logging.info(f"Purged {deleted_total} chunks for source variants: {candidates}")

    if deleted_total == 0:
        # Help you discover what 'source' actually looks like in your store
        sample = coll.get(limit=10, include=["metadatas"])
        present = {m.get("source") for m in (sample.get("metadatas") or [])}
        logging.warning(f"No matches. Sample 'source' values found: {present}")


# ---------------------------
# Retrieval & QA Chain
# ---------------------------
def create_retriever(vector_db: Chroma, llm: ChatOllama):
    from langchain.prompts import PromptTemplate
    QUERY_PROMPT = PromptTemplate(
        input_variables=["question"],
        template=(
            "Rewrite the user question into exactly 5 different search queries "
            "that could retrieve relevant documents from a vector database.\n"
            "Return ONLY the 5 queries, one per line, with no numbering, bullet points, "
            "or additional text.\n"
            "Question: {question}"
        ),
    )
    retriever = MultiQueryRetriever.from_llm(
        retriever=vector_db.as_retriever(search_kwargs={"k": 4}),
        llm=llm,
        prompt=QUERY_PROMPT,
    )
    logging.info("Retriever ready (multi-query).")
    return retriever


def _format_docs(docs: List[Document]) -> str:
    def fmt(d: Document):
        src = os.path.basename(d.metadata.get("source", "unknown"))
        page = d.metadata.get("page", "?")
        return f"[source: {src} p.{page}]\n{d.page_content}"
    return "\n\n---\n\n".join(fmt(d) for d in docs)


def create_chain(retriever, llm: ChatOllama):
    system = (
        "You are a concise assistant. Answer ONLY using the provided context. "
        "If the answer is not in the context, say you don't know."
    )
    template = "Context:\n{context}\n\nUser question: {question}"

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system),
            ("human", template),
            MessagesPlaceholder("scratch"),
        ]
    )

    chain = (
        {
            "context": retriever | RunnableLambda(_format_docs),
            "question": RunnablePassthrough(),
            "scratch": RunnableLambda(lambda _: []),
        }
        | prompt
        | llm
        | StrOutputParser()
    )
    logging.info("RAG chain assembled.")
    return chain


# ---------------------------
# Build step (shared by CLI and UI)
# ---------------------------
def build_chain(args):
    """
    Build and return a ready-to-use RAG chain based on CLI args.
    Performs (optional) rebuild/reindex, ingests documents, and prepares the chain.
    """
    # Resolve input files
    docs_to_ingest = resolve_input_paths(args.docs)
    reindex_targets = resolve_input_paths(args.reindex)

    if args.rebuild and os.path.exists(PERSIST_DIR):
        logging.info(f"Rebuilding: removing {PERSIST_DIR}")
        shutil.rmtree(PERSIST_DIR)

    # Ensure models available
    pull_model_if_needed(EMBEDDING_MODEL)
    pull_model_if_needed(MODEL_NAME)

    # Embeddings + Vector DB
    embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL)
    vector_db = open_or_create_chroma(embeddings)

    # Purge targets (if any), then re-add via normal ingest
    if reindex_targets:
        for p in reindex_targets:
            purge_source(vector_db, p)

    # Ingest & index
    data = ingest_documents(docs_to_ingest)
    if data:
        chunks = split_documents(data)
        add_chunks_dedup(vector_db, chunks)

    # LLM & Retriever
    llm = ChatOllama(model=MODEL_NAME, temperature=args.temperature, num_ctx=args.num_ctx)
    retriever = create_retriever(vector_db, llm)
    chain = create_chain(retriever, llm)
    return chain


# ---------------------------
# Main / CLI + UI
# ---------------------------
def main():
    parser = argparse.ArgumentParser(description="Iconix RAG")
    parser.add_argument(
        "--docs",
        nargs="+",
        default=DEFAULT_DOCS,
        help="PDF/Markdown files or globs to ingest (e.g. ./knowledge-store/*.pdf ./docs/*.md)",
    )
    parser.add_argument(
        "--reindex",
        nargs="*",
        default=[],
        help="Specific file(s) to purge and reindex (path/glob).",
    )
    parser.add_argument(
        "--rebuild",
        action="store_true",
        help="Delete the entire Chroma store and rebuild from scratch.",
    )
    parser.add_argument(
        "--ask",
        type=str,
        default="How to report BOI?",
        help="Question to ask after (re)indexing (CLI mode only).",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.2,
        help="LLM temperature.",
    )
    parser.add_argument(
        "--num_ctx",
        type=int,
        default=4096,
        help="LLM context window.",
    )
    parser.add_argument(
        "--ui",
        action="store_true",
        help="Launch a Gradio UI for interactive questions.",
    )
    parser.add_argument(
        "--host",
        type=str,
        default="0.0.0.0",
        help="Gradio host (UI mode).",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=7860,
        help="Gradio port (UI mode).",
    )

    args = parser.parse_args()

    # Build the chain once (does indexing if needed)
    chain = build_chain(args)

    if args.ui:
        # --- Gradio UI mode ---
        def answer(question: str) -> str:
            if not question or not question.strip():
                return "Please enter a question."
            try:
                return chain.invoke(question.strip())
            except Exception as e:
                logging.exception("Error while answering question")
                return f"An error occurred: {e}"

        with gr.Blocks(title="Iconix RAG") as demo:
            gr.Markdown("# Iconix RAG — Ask your documents")
            question = gr.Textbox(
                label="Your question",
                placeholder="Ask something about your documents…",
                lines=2,
                autofocus=True,
            )
            ask_btn = gr.Button("Ask")
            output = gr.Textbox(label="Answer", lines=15)

            ask_btn.click(fn=answer, inputs=question, outputs=output)
            question.submit(fn=answer, inputs=question, outputs=output)

            gr.Markdown(
                "Tip: If you changed your documents, restart with `--rebuild` or use `--reindex path/to/file.pdf`."
            )

        demo.queue().launch(
            server_name=args.host,
            server_port=args.port,
            show_error=True,
        )
    else:
        # --- CLI mode (original behavior) ---
        print("\n=== Response ===\n")
        print(chain.invoke(args.ask))


if __name__ == "__main__":
    main()
