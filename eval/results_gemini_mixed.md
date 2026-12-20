# Evaluation Results

- Test questions: **12**
- Retriever: **TF-IDF (word unigrams + bigrams), top-k=3**
- Retrieval hit-rate@3: **100.0%**
- Mean faithfulness proxy: **91.3%**

| ID | Retrieval hit@3 | Faithfulness proxy | Generation |
|---|---:|---:|---|
| q01 | 1 | 86.7% | gemini |
| q02 | 1 | 93.3% | gemini |
| q03 | 1 | 74.2% | gemini |
| q04 | 1 | 100.0% | gemini |
| q05 | 1 | 100.0% | gemini |
| q06 | 1 | 95.7% | gemini |
| q07 | 1 | 82.1% | gemini |
| q08 | 1 | 100.0% | gemini |
| q09 | 1 | 66.7% | gemini |
| q10 | 1 | 100.0% | gemini |
| q11 | 1 | 100.0% | gemini |
| q12 | 1 | 97.0% | extractive_fallback |

> Faithfulness is a lexical-overlap proxy, not a semantic entailment score. Review answers manually before making quality claims.
