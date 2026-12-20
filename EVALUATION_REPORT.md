# RAG Answer Quality Lab
## Evaluation Report

### 1. Objective

The objective of this evaluation is to assess the retrieval performance and answer faithfulness of the developed RAG system.

The system was tested using 12 manually labelled questions over a knowledge base containing 24 Markdown documents.

### 2. Experimental Setup

| Parameter | Configuration |
|---|---|
| Knowledge base | 24 documents |
| Evaluation questions | 12 |
| Retrieval algorithm | TF-IDF |
| Features | Word unigrams and bigrams |
| Retrieval depth | Top-3 |
| Generation models | Gemini 3.5 Flash Lite / Extractive fallback |
| Retrieval metric | Hit@3 |
| Answer metric | Lexical faithfulness proxy |

### 3. Evaluation Metrics

**Retrieval Hit@3**

Measures whether at least one manually labelled relevant document appears in the top three retrieved document IDs.

**Faithfulness Proxy**

Measures the proportion of meaningful answer tokens that also appear in the retrieved context.

This is a lexical-overlap measurement and does not establish semantic entailment.

### 4. Experimental Results

Two configurations were evaluated.

| Metric | Gemini Mixed Mode | Extractive Fallback |
|---|---:|---:|
| Questions evaluated | 12 | 12 |
| Retrieval Hit@3 | 100.0% | 100.0% |
| Mean faithfulness proxy | 91.3% | 96.8% |
| Gemini-generated answers | 11 | 0 |
| Extractive fallback answers | 1 | 12 |

### 5. Result Analysis

**Retrieval Performance**

Both configurations achieved 100% Hit@3. Every evaluation question had at least one manually labelled relevant document within the top three retrieved document IDs.

**Answer Faithfulness**

The extractive fallback achieved a higher lexical-overlap score than Gemini.

This is expected because the fallback reuses wording directly from retrieved passages, whereas Gemini may paraphrase the same information.

A higher lexical-overlap score does not necessarily indicate better factual accuracy.

**Fallback Behaviour**

During the Gemini evaluation, one API request encountered a network-resolution error. The application automatically switched to extractive fallback and completed the evaluation.

### 6. Conclusion

The evaluation demonstrates that the prototype successfully performs document retrieval, context-based answer generation, source tracking, and automatic fallback.

Both configurations achieved 100% Retrieval Hit@3 on the 12-question evaluation dataset.

The results provide an initial assessment of the system. Further testing with larger datasets and semantic faithfulness evaluation would be required before drawing conclusions about production-level reliability.

### 7. Reproducibility

The evaluation can be reproduced using:

```bash
python eval/evaluate.py
```

For the offline extractive baseline, run without `GEMINI_API_KEY` configured.