from backend.rag.chain import ask_question


result = ask_question(
    question="How many annual leave days do employees receive?",
    user_role="employee",
)

print("\nANSWER:")
print(result["answer"])

print("\nSOURCES:")

for source in result["sources"]:
    print(
        f"- {source['document']} "
        f"(page {source['page']})"
    )