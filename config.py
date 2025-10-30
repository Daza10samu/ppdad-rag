import os
from dataclasses import dataclass
from dotenv import load_dotenv


load_dotenv()


@dataclass
class Settings:
    deepseek_api_key: str = os.getenv("DEEPSEEK_API_KEY", "")
    deepseek_base_url: str = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")

    # Embedding configuration (local by default via sentence-transformers)
    embedding_provider: str = os.getenv("EMBEDDING_PROVIDER", "local")  # "local" or "deepseek"
    embedding_model: str = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")

    qdrant_host: str = os.getenv("QDRANT_HOST", os.getenv("CHROMA_HOST", "127.0.0.1"))
    qdrant_http_port: int = int(os.getenv("QDRANT_HTTP_PORT", os.getenv("CHROMA_PORT", "6333")))
    qdrant_grpc_port: int = int(os.getenv("QDRANT_GRPC_PORT", "6334"))
    qdrant_ssl: bool = os.getenv("QDRANT_SSL", os.getenv("CHROMA_SSL", "false")).lower() in {"true", "1", "yes", "y"}

    qdrant_collection: str = os.getenv("QDRANT_COLLECTION", os.getenv("CHROMA_COLLECTION", "documents"))

    chat_model: str = os.getenv("CHAT_MODEL", "deepseek-chat")

    chunk_size: int = int(os.getenv("CHUNK_SIZE", "800"))
    chunk_overlap: int = int(os.getenv("CHUNK_OVERLAP", "150"))
    top_k: int = int(os.getenv("TOP_K", "4"))


settings = Settings()


def validate_settings() -> None:
    if not settings.deepseek_api_key:
        # Not raising to allow local-embedding flows; warn that chat will fail.
        print("[WARN] DEEPSEEK_API_KEY is not set. Chat generation will fail. Set it in .env if you use --generate.")

    # Basic sanity checks
    if not settings.qdrant_host:
        raise ValueError("QDRANT_HOST must be set")
    if not (0 < settings.qdrant_http_port < 65536):
        raise ValueError("QDRANT_HTTP_PORT must be a valid TCP port")
    if not (0 < settings.qdrant_grpc_port < 65536):
        raise ValueError("QDRANT_GRPC_PORT must be a valid TCP port")
