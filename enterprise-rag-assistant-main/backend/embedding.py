from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)


def generate_embedding(text: str) -> list[float]:
    vector = model.encode(text)
    return vector.tolist()


if __name__ == "__main__":
    sample_text = "Employees are entitled to 20 days of annual leave."

    vector = generate_embedding(sample_text)

    print("Embedding generated successfully!")
    print(f"Vector dimension: {len(vector)}")
    print(f"First 5 values: {vector[:5]}")