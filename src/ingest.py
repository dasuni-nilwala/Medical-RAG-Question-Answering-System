
from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer

# Project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
DOCUMENTS_DIR = PROJECT_DIR / "data" / "medical_docs"
DATABASE_DIR = PROJECT_DIR / "chroma_db"

# Embedding model
MODEL_NAME = "all-MiniLM-L6-v2"


def load_documents():
    """Read medical text files."""

    documents = []

    for file_path in DOCUMENTS_DIR.glob("*.txt"):
        text = file_path.read_text(encoding="utf-8")

        documents.append({
            "text": text,
            "source": file_path.name
        })

    return documents


def split_into_chunks(text, chunk_size=120, overlap=30):
    """Split text into smaller overlapping sections."""

    words = text.split()
    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size

        chunk = " ".join(words[start:end])
        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def main():
    print("Loading medical documents...")

    documents = load_documents()

    if not documents:
        print("No medical documents found!")
        return

    all_chunks = []
    all_metadata = []
    all_ids = []

    for document in documents:
        chunks = split_into_chunks(document["text"])

        for index, chunk in enumerate(chunks):
            all_chunks.append(chunk)

            all_metadata.append({
                "source": document["source"]
            })

            all_ids.append(
                f"{document['source']}_{index}"
            )

    print(f"Total chunks: {len(all_chunks)}")

    print("\nLoading embedding model...")

    model = SentenceTransformer(MODEL_NAME)

    print("Creating embeddings...")

    embeddings = model.encode(
        all_chunks,
        show_progress_bar=True
    ).tolist()

    print("\nConnecting to ChromaDB...")

    client = chromadb.PersistentClient(
        path=str(DATABASE_DIR)
    )

    collection = client.get_or_create_collection(
        name="medical_knowledge"
    )

    print("Saving medical information...")

    collection.upsert(
        ids=all_ids,
        documents=all_chunks,
        metadatas=all_metadata,
        embeddings=embeddings
    )

    print("\n---------------------------")
    print("Knowledge base created!")
    print(f"Documents: {len(documents)}")
    print(f"Chunks stored: {len(all_chunks)}")
    print("---------------------------")


if __name__ == "__main__":
    main()

