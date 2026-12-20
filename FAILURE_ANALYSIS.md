# RAG Answer Quality Lab
## Failure Analysis

### 1. Overview

The project implements a basic RAG pipeline using TF-IDF retrieval and Gemini-based answer generation. Although the system performed well on the demonstration dataset, several limitations and failure cases were identified during development and evaluation.

### 2. Observed Failures and Limitations

**1. Lexical Retrieval Limitations**

The retriever uses TF-IDF with word unigrams and bigrams. It performs well when queries share vocabulary with the source documents but may struggle with synonyms or semantically similar expressions that use different words.

For example, a query about "text meaning vectors" may not retrieve a document about "text embeddings" as effectively as a semantic retrieval system.

**Possible improvement:** Introduce sentence-transformer embeddings or hybrid retrieval combining lexical and semantic search.

**2. Chunk Boundary Issues**

The system uses fixed-size character-based chunking with overlap. This can split headings, paragraphs, or related explanations across multiple chunks.

Although overlap helps preserve context, excessive overlap can introduce duplicate content and reduce retrieval diversity.

**Possible improvement:** Implement recursive or heading-aware chunking with token-based size limits.

**3. Limitations of the Faithfulness Metric**

The evaluation uses lexical overlap to estimate answer faithfulness. It cannot understand meaning, negation, or logical contradictions.

A correct paraphrased answer may receive a lower score, while an incorrect answer that copies source wording may receive a high score.

**Possible improvement:** Use entailment-based evaluation, an LLM-as-judge approach, and manual verification of selected answers.

**4. Gemini API and Network Failure**

During the Gemini evaluation, one request failed because of a network-resolution error (`getaddrinfo failed`).

The application automatically switched to the extractive fallback and completed the evaluation instead of terminating.

**Possible improvement:** Add retry handling, API availability monitoring, and clearer error logging.

**5. Small Evaluation Dataset**

The evaluation contains only 12 questions over 24 curated documents. A 100% retrieval hit-rate on this small dataset does not establish general retrieval reliability.

**Possible improvement:** Expand the evaluation dataset with paraphrased questions, ambiguous queries, unanswerable questions, and independently reviewed relevance labels.

### 3. Key Lessons

- High retrieval scores do not automatically guarantee correct generated answers.
- Lexical similarity and semantic relevance are different.
- Extractive answers can score highly on lexical overlap without necessarily being more useful or accurate.
- API failures should not cause the entire application to stop.
- Evaluation results must be interpreted in the context of dataset size and metric limitations.

### 4. Future Improvements

1. Implement semantic embeddings and hybrid retrieval.
2. Introduce heading-aware chunking.
3. Add a reranking stage to improve context selection.
4. Develop a semantic faithfulness evaluator.
5. Expand the test dataset and include unanswerable questions.
6. Track response latency and API usage.

### 5. Final Observation

This project demonstrates a functional RAG pipeline and a basic evaluation framework. Its main limitation is that retrieval quality and answer faithfulness are measured using relatively simple methods.

The next iteration should focus on semantic retrieval, stronger evaluation methods, and more diverse test data rather than relying solely on high lexical-overlap scores.