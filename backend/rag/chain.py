from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from backend.config import settings

from backend.rag.retriever import get_retriever


llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    api_key=settings.OPENAI_API_KEY,
)


PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an enterprise knowledge assistant.

Answer the user's question using ONLY the provided context.

If the answer cannot be found in the context, say:
"I couldn't find that information in the available documents."

Do not invent policies, rules, numbers, or procedures.

Always provide the source document names used to answer the question.

Context:
{context}
""",
        ),
        (
            "human",
            "{question}",
        ),
    ]
)


def ask_question(question: str, user_role: str):

    retriever = get_retriever(user_role)

    documents = retriever.invoke(question)

    if not documents:
        return {
            "answer": "I couldn't find that information in the available documents.",
            "sources": [],
        }

    context = "\n\n".join(
        document.page_content
        for document in documents
    )

    messages = PROMPT.format_messages(
        context=context,
        question=question,
    )

    response = llm.invoke(messages)

    sources = []

    for document in documents:

        source = {
            "document": document.metadata.get("source"),
            "page": document.metadata.get("page"),
        }

        if source not in sources:
            sources.append(source)

    return {
        "answer": response.content,
        "sources": sources,
    }