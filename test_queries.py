from rag_system import build_index, rag_query


def main():
    # Build index from default 'documents' folder
    build_index("documents")

    # Simple query
    res = rag_query("What are the main topics covered?", generate=False)
    print(res)


if __name__ == "__main__":
    main()
