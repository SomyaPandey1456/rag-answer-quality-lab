import json, csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.rag import Retriever, generate_answer, faithfulness_proxy

ROOT = Path(__file__).resolve().parents[1]
TOP_K = 3

def main():
    questions = json.loads((ROOT / "eval" / "questions.json").read_text(encoding="utf-8"))
    retriever = Retriever()
    rows = []
    for item in questions:
        hits = retriever.retrieve(item["question"], TOP_K)
        retrieved_ids = list(dict.fromkeys(h["doc_id"] for h in hits))
        hit = int(bool(set(retrieved_ids) & set(item["gold_docs"])))
        answer, mode = generate_answer(item["question"], hits)
        faith = faithfulness_proxy(answer, hits)
        rows.append({
            "id": item["id"], "question": item["question"],
            "retrieved_docs": ";".join(retrieved_ids),
            "gold_docs": ";".join(item["gold_docs"]),
            "hit_at_3": hit, "faithfulness_proxy": faith, "generation_mode": mode,
            "answer": answer.replace("\n", " ")
        })
        print(f"{item['id']}: hit@3={hit}, faithfulness_proxy={faith:.3f}, mode={mode}")

    hit_rate = sum(r["hit_at_3"] for r in rows) / len(rows)
    avg_faith = sum(r["faithfulness_proxy"] for r in rows) / len(rows)
    csv_path = ROOT / "eval" / "results.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader(); writer.writerows(rows)

    md = [
        "# Evaluation Results", "",
        f"- Test questions: **{len(rows)}**",
        f"- Retriever: **TF-IDF (word unigrams + bigrams), top-k={TOP_K}**",
        f"- Retrieval hit-rate@{TOP_K}: **{hit_rate:.1%}**",
        f"- Mean faithfulness proxy: **{avg_faith:.1%}**",
        "",
        "| ID | Retrieval hit@3 | Faithfulness proxy | Generation |",
        "|---|---:|---:|---|"
    ]
    for r in rows:
        md.append(f"| {r['id']} | {r['hit_at_3']} | {r['faithfulness_proxy']:.1%} | {r['generation_mode']} |")
    md += ["", "> Faithfulness is a lexical-overlap proxy, not a semantic entailment score. Review answers manually before making quality claims.", ""]
    (ROOT / "eval" / "results.md").write_text("\n".join(md), encoding="utf-8")
    print(f"\nRetrieval hit-rate@{TOP_K}: {hit_rate:.1%}")
    print(f"Mean faithfulness proxy: {avg_faith:.1%}")
    print(f"Saved: {csv_path} and eval/results.md")

if __name__ == "__main__":
    main()
