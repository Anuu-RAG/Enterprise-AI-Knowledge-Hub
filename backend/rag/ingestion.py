from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


DOCUMENTS_DIR = Path("data/documents")


# Defines which roles can access each document.
DOCUMENT_ACCESS = {
    "employee_handbook.pdf": ["employee", "admin"],
    "leave_attendance_policy.pdf": ["employee", "admin"],
    "expense_reimbursement_policy.pdf": ["employee", "admin"],
    "it_security_policy.pdf": ["employee", "admin"],
}


def load_documents() -> list[Document]:
    documents = []

    for pdf_path in DOCUMENTS_DIR.glob("*.pdf"):

        loader = PyPDFLoader(str(pdf_path))
        pages = loader.load()

        access_roles = DOCUMENT_ACCESS.get(
            pdf_path.name,
            ["admin"]
        )

        for page in pages:
            page.metadata["source"] = pdf_path.name
            page.metadata["document_type"] = pdf_path.stem
            page.metadata["access_roles"] = access_roles

        documents.extend(pages)

    return documents


def split_documents(
    documents: list[Document],
) -> list[Document]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ],
    )

    chunks = splitter.split_documents(documents)

    for index, chunk in enumerate(chunks):
        chunk.metadata["chunk_id"] = index

    return chunks