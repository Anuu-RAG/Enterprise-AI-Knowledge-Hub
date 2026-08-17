from backend.rag.retriever import get_retriever


def test_retrieval():

    question = "How many annual leave days do employees receive?"

    retriever = get_retriever("employee")

    documents = retriever.invoke(question)

    print(f"\nRetrieved {len(documents)} documents\n")

    for i, doc in enumerate(documents, start=1):

        print("=" * 80)
        print(f"RESULT {i}")

        print("SOURCE:", doc.metadata.get("source"))
        print("PAGE:", doc.metadata.get("page"))
        print("CHUNK ID:", doc.metadata.get("chunk_id"))
        print("ACCESS ROLES:", doc.metadata.get("access_roles"))

        print("\nCONTENT:")
        print(doc.page_content)


if __name__ == "__main__":
    test_retrieval()