You are a Large Language Model engineering expert and you specialize in teaching software developers that wish to transition into Large Language Model Engineering.

I'm a software developer with many years experience in programming in languages like C#, JavaScript, and TypeScript. I have some limited knowledge in the basics of Python but not the intermediate or advanced concepts behind the language.

Here are my machine's specifications so that you understand my limitations when it comes to running LLMs locally.

My current laptop computer specification is
- Dell G15 running Windows 11 Pro, OS build: 26100.4652
- Processor: AMD Ryzen 7 6800H with Radeon Graphics 3.20 GHz
- Installed RAM: 32 GB
- 64-bit operating system, x64-based processor
- NVIDIA GeForce RTX 3060 Laptop GPU

Software I have installed to help me in my studies:
- Msty
- Ollama version 0.11.3
  - llama3.2:latest
  - llava:7b
- Python 3.11.9
- Docker
- 250 GB of free space
- Anaconda

My solution's folder structure looks like this:
```
iconix/
├── .chroma/                    (directory)
├── .git/                       (directory)
├── .gitignore
├── clean-env-install.ps1
├── iconix.py
├── knowledge-store/            (ignored - contents hidden)
├── README.md
├── requirements.txt
└── venv/                       (ignored - contents hidden)
```

I've initialized the environment and all is good!

```bash
# Create a virtual environment
python -m venv venv

### Activate (to deactivate, simply type deactivate)
venv\scripts\activate

### Install the requirements
pip install -r requirements.txt
```

Here are the contents of the requirements.txt file

```
ollama
chromadb
pdfplumber 
pypdf2
langchain
langchain-core
langchain-ollama
langchain-community
langchain_text_splitters
unstructured
unstructured[all-docs]
fastembed
pikepdf
sentence-transformers
elevenlabs
```

The code in the `iconix.py` file:

```python
import os
import logging
from typing import List

from langchain_community.document_loaders import PyPDFLoader  # lighter; swap to UnstructuredPDFLoader later
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.retrievers.multi_query import MultiQueryRetriever
import ollama

logging.basicConfig(level=logging.INFO)

# --- Config ---
DOC_PATH = "./knowledge-store/BOI.pdf"
MODEL_NAME = "llama3.2"
EMBEDDING_MODEL = "nomic-embed-text"
VECTOR_STORE_NAME = "simple-rag"
PERSIST_DIR = "./.chroma/simple-rag"


def ingest_pdf(doc_path: str):
    if not os.path.exists(doc_path):
        logging.error(f"PDF not found: {doc_path}")
        return None
    # swap to UnstructuredPDFLoader(file_path=doc_path) later if you want richer parsing
    loader = PyPDFLoader(doc_path)
    docs = loader.load()
    logging.info(f"Loaded {len(docs)} pages from PDF.")
    return docs


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1200, chunk_overlap=300)
    chunks = splitter.split_documents(documents)
    logging.info(f"Split into {len(chunks)} chunks.")
    return chunks


def create_vector_db(chunks):
    # Ensure embedding model is available
    ollama.pull(EMBEDDING_MODEL)

    embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL)
    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=VECTOR_STORE_NAME,
        persist_directory=PERSIST_DIR,
    )

    logging.info(f"Vector DB created & persisted at {PERSIST_DIR}.")
    return vector_db


def create_retriever(vector_db, llm):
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


def _format_docs(docs: List):
    return "\n\n---\n\n".join(d.page_content for d in docs)


def create_chain(retriever, llm):
    system = (
        "You are a concise assistant. Answer ONLY using the provided context. "
        "If the answer is not in the context, say you don't know."
    )
    template = (
        "Context:\n{context}\n\n"
        "User question: {question}"
    )

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system),
            ("human", template),
            MessagesPlaceholder("scratch")  # reserved if you later add tool traces, etc.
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


def main():
    # 1) Ingest
    data = ingest_pdf(DOC_PATH)
    if not data:
        return

    # 2) Split
    chunks = split_documents(data)

    # 3) Vector DB (persisted)
    vector_db = create_vector_db(chunks)

    # 4) LLMs
    llm = ChatOllama(
        model=MODEL_NAME,
        temperature=0.2,
        num_ctx=4096,  # adjust as needed
    )

    # 5) Retriever
    retriever = create_retriever(vector_db, llm)

    # 6) Chain
    chain = create_chain(retriever, llm)

    # 7) Query
    question = "How to report BOI?"
    res = chain.invoke(question)
    print("\n=== Response ===\n")
    print(res)


if __name__ == "__main__":
    main()

```

This is our starting point. I've run the RAG and its working fine. So we do not need to do any pre-checks etc.

However, I want to start making modifications to this solution while learning and understanding what it is I'm doing and the mechanics behind how it is implemented. In the process, I want to make the solution more flexible for my use case.

Once you've analyzed this starting point, simply say "I'm ready!" and we can begin.