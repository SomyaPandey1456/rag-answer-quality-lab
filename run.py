from src.rag import Retriever, generate_answer
import argparse

def main():
    parser = argparse.ArgumentParser(description="Ask the local RAG knowledge base.")
    parser.add_argument("question", help="Question to ask")
    parser.add_argument("--top-k", type=int, default=3)
    args = parser.parse_args()

    retriever = Retriever()
    hits = retriever.retrieve(args.question, args.top_k)
    answer, mode = generate_answer(args.question, hits)
    print(f"\\nANSWER ({mode})\\n{answer}\\n")
    print("SOURCES")
    for hit in hits:
        print(f"- {hit['doc_id']} | chunk={hit['chunk_id']} | score={hit['score']:.3f}")

if __name__ == "__main__":
    main()
