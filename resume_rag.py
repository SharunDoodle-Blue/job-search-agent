"""
RAG (Retrieval-Augmented Generation) for Resume Parsing
Using ChromaDB + sentence-transformers
"""

from chromadb import PersistentClient
from chromadb.utils import embedding_functions
from typing import List, Dict

# Initialize ChromaDB (persistent storage)
CHROMA_PATH = "chroma_db"
client = PersistentClient(path=CHROMA_PATH)

# Use a good embedding model
embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# Create or get collection for resume examples
collection = client.get_or_create_collection(
    name="resume_examples",
    embedding_function=embedding_function,
    metadata={"hnsw:space": "cosine"}
)


def add_resume_example(
    resume_text: str,
    parsed_output: dict,
    resume_id: str = None
):
    """
    Add a high-quality resume + its parsed structured output to the vector DB.
    """
    if resume_id is None:
        resume_id = str(hash(resume_text))

    collection.add(
        documents=[resume_text],
        metadatas=[{"parsed_output": str(parsed_output)}],
        ids=[resume_id]
    )
    print(f"Added resume example with ID: {resume_id}")


def retrieve_similar_resumes(resume_text: str, top_k: int = 3) -> List[Dict]:
    """
    Retrieve top-k most similar resume examples from the vector database.
    """
    results = collection.query(
        query_texts=[resume_text],
        n_results=top_k
    )

    retrieved = []
    for i in range(len(results["ids"][0])):
        retrieved.append({
            "resume_text": results["documents"][0][i],
            "parsed_output": results["metadatas"][0][i].get("parsed_output"),
            "distance": results["distances"][0][i]
        })
    return retrieved


def get_rag_context(resume_text: str, top_k: int = 3) -> str:
    """
    Generate context string from retrieved examples for the LLM prompt.
    """
    similar_resumes = retrieve_similar_resumes(resume_text, top_k=top_k)

    context = "Here are some examples of well-parsed resumes:\n\n"
    for i, example in enumerate(similar_resumes, 1):
        context += f"Example {i}:\n"
        context += f"Resume Text: {example['resume_text'][:500]}...\n"
        context += f"Parsed Output: {example['parsed_output']}\n\n"

    return context


# Seed some good examples (run this once)
def seed_initial_examples():
    """Add a few high-quality parsed resume examples"""
    example_1 = {
        "resume_text": """John Doe
Senior Software Engineer with 7 years of experience in Python, React, and AWS.
Worked at Google and Microsoft. Built scalable systems handling 1M+ users.""",
        "parsed_output": {
            "name": "John Doe",
            "skills": ["Python", "React", "AWS", "System Design"],
            "experience_years": 7,
            "companies": ["Google", "Microsoft"],
            "achievements": ["Built scalable systems handling 1M+ users"]
        }
    }

    add_resume_example(
        resume_text=example_1["resume_text"],
        parsed_output=example_1["parsed_output"],
        resume_id="example_001"
    )

    print("Initial RAG examples seeded successfully!")


if __name__ == "__main__":
    seed_initial_examples()
