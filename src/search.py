import numpy as np
from sentence_transformers import SentenceTransformer
from data_loader import load_pdf, remove_short_pages
from chunker import make_chunks

# --- setup: runs once ---
model = SentenceTransformer("all-MiniLM-L6-v2")

pages = load_pdf("../data/NeuralNetworks.pdf")
chunks = make_chunks(remove_short_pages(pages), "NeuralNetworks.pdf")

texts = [c["text"] for c in chunks]
chunk_vectors = model.encode(texts)


# --- functions ---
def search(question, k=3):
    q_vector = model.encode(question)
    scores = chunk_vectors @ q_vector
    top = np.argsort(scores)[::-1][:k]

    results = []
    for i in top:
        results.append({
            "score": float(scores[i]),
            "page": chunks[i]["page"],
            "text": chunks[i]["text"],
        })
    return results


def show(results):
    for r in results:
        print(round(r["score"], 3), "page", r["page"])
        print(r["text"][:150])
        print("---")


# --- tests: only when running this file directly ---
if __name__ == "__main__":
    print(chunk_vectors.shape)

    show(search("Adaptive Moment Estimation"))
    show(search("How can the learning rate change for each parameter during training?"))
    show(search("What is the capital of France?"))

