import os, re
from pathlib import Path
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ROOT = Path(__file__).resolve().parents[1]
DOC_DIR = ROOT / "data" / "docs"

def tokenize(text):
    return re.findall(r"[a-z0-9]+", text.lower())

def load_documents():
    docs = []
    for path in sorted(DOC_DIR.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        docs.append({"doc_id": path.name, "text": text})
    return docs

def chunk_text(text, chunk_size=650, overlap=100):
    # Character-based baseline chunking; overlap preserves boundary context.
    chunks, start = [], 0
    while start < len(text):
        end = min(len(text), start + chunk_size)
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end == len(text):
            break
        start = max(start + 1, end - overlap)
    return chunks

class Retriever:
    def __init__(self):
        self.documents = load_documents()
        self.chunks = []
        for doc in self.documents:
            for i, chunk in enumerate(chunk_text(doc["text"])):
                self.chunks.append({
                    "doc_id": doc["doc_id"], "chunk_id": i, "text": chunk
                })
        self.vectorizer = TfidfVectorizer(
            lowercase=True, stop_words="english", ngram_range=(1, 2),
            sublinear_tf=True
        )
        self.matrix = self.vectorizer.fit_transform([c["text"] for c in self.chunks])

    def retrieve(self, query, top_k=3):
        q = self.vectorizer.transform([query])
        scores = cosine_similarity(q, self.matrix).ravel()
        ranked = scores.argsort()[::-1][:top_k]
        return [{**self.chunks[i], "score": float(scores[i])} for i in ranked]

def generate_answer(question, retrieved):
    context = "\\n\\n".join(
        f"[{x['doc_id']} | chunk {x['chunk_id']}]\\n{x['text']}" for x in retrieved
    )
    api_key = os.getenv("GEMINI_API_KEY")
    if api_key:
        try:
            from google import genai
            client = genai.Client(api_key=api_key)
            model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
            prompt = f"""You are a careful document question-answering assistant.
Answer the question using ONLY the context below. If the context does not contain
the answer, say: "The available documents do not provide enough information."
Do not invent facts or citations. Keep the answer concise.

CONTEXT:
{context}

QUESTION: {question}
ANSWER:"""
            response = client.models.generate_content(model=model, contents=prompt)
            if response.text:
                return response.text.strip(), "gemini"
        except Exception as exc:
            print(f"[WARN] Gemini call failed; using extractive fallback: {exc}")
    # Deterministic offline fallback: return the highest-ranked evidence passages.
    passages = [x["text"].replace("#", "").strip() for x in retrieved[:2]]
    return "Evidence-based extractive response: " + " ".join(passages), "extractive_fallback"

def faithfulness_proxy(answer, retrieved):
    """Lexical support proxy: share of meaningful answer tokens found in retrieved context.
    This is a transparent baseline, NOT a semantic entailment metric.
    """
    stop = set("""the a an and or but if then is are was were be been being to of in on for
    with by from as at it its this that these those can may should would could do does did
    have has had not no than into about using use used""".split())
    answer_terms = [t for t in tokenize(answer) if t not in stop and len(t) > 2]
    context_terms = set(tokenize(" ".join(x["text"] for x in retrieved)))
    if not answer_terms:
        return 0.0
    supported = sum(1 for t in answer_terms if t in context_terms)
    return round(supported / len(answer_terms), 4)
