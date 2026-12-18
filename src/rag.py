
from pathlib import Path
import chromadb
import ollama
from sentence_transformers import SentenceTransformer

# Project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATABASE_DIR = PROJECT_DIR / "chroma_db"

# Models
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
LLM_MODEL = "llama3.2"


def retrieve_documents(question, top_k=2):
    """Find relevant medical information."""

    model = SentenceTransformer(EMBEDDING_MODEL)

    question_embedding = model.encode(question).tolist()

    client = chromadb.PersistentClient(
        path=str(DATABASE_DIR)
    )

    collection = client.get_collection(
        name="medical_knowledge"
    )

    if collection.count() == 0:
        return []

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=min(top_k, collection.count())
    )

    print("\nDEBUG - Retrieved sources and distances:")

    for source, distance in zip(
    results["metadatas"][0],
    results["distances"][0]
):
     print(source["source"], "| Distance:", round(distance, 4))

    retrieved_documents = []

    for i in range(len(results["documents"][0])):
        retrieved_documents.append({
            "text": results["documents"][0][i],
            "source": results["metadatas"][0][i]["source"]
        })

    return retrieved_documents


def generate_answer(question, documents):
    """Generate an answer using retrieved information."""

    if not documents:
        return "I could not find relevant information in the medical knowledge base."

    context = ""

    for document in documents:
        context += (
            "\nSource: " + document["source"]
            + "\nInformation: " + document["text"]
            + "\n"
        )

    prompt = f"""
You are an educational medical information assistant.

Answer the user's question using ONLY the medical information
provided in the context below.

Rules:
1. Do not invent medical facts.
2. If the context does not contain enough information,
   clearly say so.
3. Explain information in simple language.
4. Do not diagnose illnesses or prescribe treatment.
5. Encourage users to consult qualified healthcare
   professionals for personal medical concerns.
6. Mention the document sources used.

MEDICAL INFORMATION:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    response = ollama.chat(
        model=LLM_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


def main():
    print("================================")
    print("MEDICAL RAG QUESTION ANSWERING")
    print("================================")

    question = input("\nEnter your medical question: ")

    print("\nSearching medical knowledge base...")

    documents = retrieve_documents(question)

    print("Retrieved", len(documents), "document chunks.")

    print("\nGenerating AI answer...")

    answer = generate_answer(question, documents)

    print("\n================================")
    print("AI GENERATED ANSWER")
    print("================================")

    print(answer)

    print("\n================================")
    print("SOURCES")
    print("================================")

    for document in documents:
        print("-", document["source"])

    print("\nAnswer generation completed!")


if __name__ == "__main__":
    main()
