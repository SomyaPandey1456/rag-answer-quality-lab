# Evaluation Results

- Test questions: **12**
- Retriever: **TF-IDF (word unigrams + bigrams), top-k=3**
- Retrieval hit-rate@3: **100.0%**
- Mean faithfulness proxy: **96.8%**

| ID | Retrieval hit@3 | Faithfulness proxy | Generation |
|---|---:|---:|---|
| q01 | 1 | 97.4% | extractive_fallback |
| q02 | 1 | 97.2% | extractive_fallback |
| q03 | 1 | 96.2% | extractive_fallback |
| q04 | 1 | 96.2% | extractive_fallback |
| q05 | 1 | 95.7% | extractive_fallback |
| q06 | 1 | 97.3% | extractive_fallback |
| q07 | 1 | 96.9% | extractive_fallback |
| q08 | 1 | 96.9% | extractive_fallback |
| q09 | 1 | 96.0% | extractive_fallback |
| q10 | 1 | 97.7% | extractive_fallback |
| q11 | 1 | 96.8% | extractive_fallback |
| q12 | 1 | 97.0% | extractive_fallback |

> Faithfulness is a lexical-overlap proxy, not a semantic entailment score. Review answers manually before making quality claims.
