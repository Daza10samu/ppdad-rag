import glob
import os
from typing import List, Dict, Any, Tuple

import requests
from rich import print

from config import settings, validate_settings


def read_text_files(folder: str) -> List[Tuple[str, str]]:
    """Read .txt and .md files from the folder. Returns list of (path, content)."""
    paths = sorted(list(glob.glob(os.path.join(folder, "**", "*.txt"), recursive=True)) +
                   list(glob.glob(os.path.join(folder, "**", "*.md"), recursive=True)))
    docs: List[Tuple[str, str]] = []
    for p in paths:
        try:
            with open(p, "r", encoding="utf-8") as f:
                docs.append((p, f.read()))
        except Exception as e:
            print(f"[yellow]Skip {p}: {e}")
    return docs


def split_text(text: str, chunk_size: int, overlap: int) -> List[str]:
    if chunk_size <= 0:
        return [text]
    tokens = text.split()
    chunks: List[str] = []
    step = max(1, chunk_size - overlap)
    for i in range(0, len(tokens), step):
        chunk_tokens = tokens[i:i + chunk_size]
        if not chunk_tokens:
            continue
        chunks.append(" ".join(chunk_tokens))
        if i + chunk_size >= len(tokens):
            break
    return chunks


# Global cache for embedding model
_embedding_model = None

def get_embedding_model():
    global _embedding_model
    if _embedding_model is None:
        try:
            from sentence_transformers import SentenceTransformer
            print("[dim]Loading embedding model (first time only)...[/dim]")
            # Using a lightweight model good for general purpose
            _embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
            print("[dim]Model loaded successfully![/dim]")
        except ImportError:
            raise RuntimeError(
                "sentence-transformers not installed. "
                "Install it with: pip install sentence-transformers"
            )
    return _embedding_model


def perform_embed_locally(texts: List[str]) -> List[List[float]]:
    """Generate embeddings using sentence-transformers locally."""
    if not texts:
        return []

    model = get_embedding_model()

    max_length = 512
    processed_texts = []
    for text in texts:
        words = text.split()
        if len(words) > max_length:
            text = " ".join(words[:max_length])
        processed_texts.append(text)

    print(f"[dim]Generating embeddings for {len(texts)} texts...[/dim]")

    embeddings = model.encode(
        processed_texts,
        show_progress_bar=True,
        convert_to_numpy=True,
        batch_size=32
    )

    return embeddings.tolist()


def deepseek_chat(prompt: str) -> str:
    if not settings.deepseek_api_key:
        raise RuntimeError("DEEPSEEK_API_KEY is not set in environment")
    url = f"{settings.deepseek_base_url.rstrip('/')}/chat/completions"
    headers = {
        "Authorization": f"Bearer {settings.deepseek_api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": settings.chat_model,
        "messages": [
            {"role": "system", "content": "You are a helpful assistant. Answer concisely."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2,
    }
    resp = requests.post(url, headers=headers, json=payload, timeout=120, verify=False)
    if resp.status_code != 200:
        raise RuntimeError(f"DeepSeek chat error {resp.status_code}: {resp.text}")
    data = resp.json()
    return data["choices"][0]["message"]["content"].strip()


# Qdrant HTTP helpers

def qdrant_base_url() -> str:
    scheme = "https" if settings.qdrant_ssl else "http"
    return f"{scheme}://{settings.qdrant_host}:{settings.qdrant_http_port}"


def qdrant_get_collection(name: str) -> Dict[str, Any] | None:
    url = f"{qdrant_base_url()}/collections/{name}"
    resp = requests.get(url, timeout=30, verify=False)
    if resp.status_code == 200:
        return resp.json()
    return None


def qdrant_create_collection(name: str, vector_size: int, distance: str = "Cosine") -> None:
    url = f"{qdrant_base_url()}/collections/{name}"
    payload = {
        "vectors": {"size": vector_size, "distance": distance}
    }
    resp = requests.put(url, json=payload, timeout=60, verify=False)
    if resp.status_code not in (200, 201):
        raise RuntimeError(f"Qdrant create collection error {resp.status_code}: {resp.text}")


def qdrant_ensure_collection(name: str, vector_size: int, distance: str = "Cosine") -> None:
    info = qdrant_get_collection(name)
    if info is None:
        qdrant_create_collection(name, vector_size, distance)
        return
    try:
        cfg = info.get("result", {}).get("config", {})
        params = cfg.get("params", {})
        vectors = params.get("vectors")
        if isinstance(vectors, dict) and "size" in vectors:
            exist_size = vectors.get("size")
            if int(exist_size) != int(vector_size):
                raise RuntimeError(f"Existing Qdrant collection '{name}' has vector size {exist_size}, but embeddings are {vector_size}. Please recreate the collection.")
        elif isinstance(vectors, dict):
            for v in vectors.values():
                if isinstance(v, dict) and "size" in v:
                    exist_size = v.get("size")
                    if int(exist_size) != int(vector_size):
                        raise RuntimeError(f"Existing Qdrant collection '{name}' has vector size {exist_size}, but embeddings are {vector_size}. Please recreate the collection.")
                    break
    except Exception:
        # If schema unreadable, best effort: proceed
        pass


def qdrant_upsert_points(collection: str, ids: List[str], vectors: List[List[float]], documents: List[str], metadatas: List[Dict[str, Any]]):
    url = f"{qdrant_base_url()}/collections/{collection}/points"
    points = []
    for pid, vec, doc, meta in zip(ids, vectors, documents, metadatas):
        payload = dict(meta)
        payload["text"] = doc
        payload["doc_id"] = pid
        numeric_id = abs(hash(pid)) % (2**63)
        points.append({"id": numeric_id, "vector": vec, "payload": payload})
    resp = requests.put(url, json={"points": points}, timeout=120, verify=False)
    if resp.status_code not in (200, 202):
        raise RuntimeError(f"Qdrant upsert error {resp.status_code}: {resp.text}")


def qdrant_search(collection: str, query_vector: List[float], limit: int) -> List[Dict[str, Any]]:
    url = f"{qdrant_base_url()}/collections/{collection}/points/search"
    payload = {
        "vector": query_vector,
        "limit": limit,
        "with_payload": True,
        "with_vector": False,
    }
    resp = requests.post(url, json=payload, timeout=60)
    if resp.status_code != 200:
        raise RuntimeError(f"Qdrant search error {resp.status_code}: {resp.text}")
    data = resp.json()
    return data.get("result", [])


def build_index(doc_folder: str = "documents") -> None:
    validate_settings()
    docs = read_text_files(doc_folder)
    if not docs:
        print(f"[yellow]No documents found in '{doc_folder}'. Add .txt or .md files and re-run.")
        return

    total_chunks = 0
    ids: List[str] = []
    texts: List[str] = []
    metas: List[Dict[str, Any]] = []

    for path, content in docs:
        chunks = split_text(content, settings.chunk_size, settings.chunk_overlap)
        for idx, ch in enumerate(chunks):
            cid = f"{os.path.basename(path)}::{idx}"
            ids.append(cid)
            texts.append(ch)
            metas.append({"source": path, "chunk": idx})
        total_chunks += len(chunks)

    print(f"Found {len(docs)} docs, {total_chunks} chunks. Creating embeddings...")
    embeddings = perform_embed_locally(texts)
    if not embeddings or not embeddings[0]:
        raise RuntimeError("No embeddings produced; check DeepSeek API key and input data.")
    vector_size = len(embeddings[0])
    qdrant_ensure_collection(settings.qdrant_collection, vector_size, distance="Cosine")
    print("Uploading to Qdrant...")
    qdrant_upsert_points(settings.qdrant_collection, ids, embeddings, texts, metas)
    print("[green]Index built successfully.")


def rag_query(question: str, top_k: int | None = None, generate: bool = False) -> Dict[str, Any]:
    validate_settings()
    k = top_k or settings.top_k
    q_emb = perform_embed_locally([question])[0]

    results = qdrant_search(settings.qdrant_collection, q_emb, k)

    ids: List[str] = []
    distances: List[float] = []
    metadatas: List[Dict[str, Any]] = []
    docs: List[str] = []
    for item in results:
        payload = item.get("payload", {}) or {}
        ids.append(payload.get("doc_id", str(item.get("id"))))
        distances.append(item.get("score"))
        metadatas.append({k: v for k, v in payload.items() if k not in ("text", "doc_id")})
        docs.append(payload.get("text", ""))

    context_parts = []
    for i, doc in enumerate(docs):
        src = metadatas[i].get("source") if i < len(metadatas) else None
        context_parts.append(f"[Source: {src}]\n{doc}")

    answer = None
    if generate:
        context = "\n\n".join(context_parts)
        prompt = (
            "You are a RAG assistant. Use the provided context to answer the question.\n"
            "If the answer is not in the context, use it as additional information for more detailed answer.\n\n"
            f"Context:\n{context}\n\nQuestion: {question}\nAnswer:"
        )
        answer = deepseek_chat(prompt)

    return {
        "question": question,
        "top_k": k,
        "ids": ids,
        "distances": distances,
        "metadatas": metadatas,
        "snippets": docs,
        "answer": answer,
    }


def _print_results(res: Dict[str, Any]) -> None:
    print("\n[bold]Query:[/bold]", res["question"]) 
    if res.get("answer"):
        print("[bold green]Answer:[/bold green]", res["answer"]) 
    print("[bold]Top results:[/bold]")
    for i, (meta, text, score) in enumerate(zip(res.get("metadatas", []), res.get("snippets", []), res.get("distances", []))):
        src = meta.get("source") if isinstance(meta, dict) else None
        print(f"{i+1}. [cyan]{src}[/cyan] (score: {score})\n{text[:300]}...\n")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Minimal RAG with DeepSeek + Qdrant (HTTP)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_index = sub.add_parser("index", help="Build index from documents/")
    p_index.add_argument("--folder", default="documents", help="Folder with .txt/.md files")

    p_query = sub.add_parser("query", help="Query the index")
    p_query.add_argument("question", help="Your question")
    p_query.add_argument("--top_k", type=int, default=None)
    p_query.add_argument("--generate", action="store_true", help="Generate final answer using DeepSeek chat")

    args = parser.parse_args()

    if args.cmd == "index":
        build_index(args.folder)
    elif args.cmd == "query":
        res = rag_query(args.question, top_k=args.top_k, generate=args.generate)
        _print_results(res)
