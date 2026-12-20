# RAG Answer Quality Lab

A lightweight Retrieval-Augmented Generation (RAG) application that answers questions using a local knowledge base of 24 documents. The project includes an evaluation harness to measure retrieval performance and answer faithfulness using a lexical-overlap proxy.

## 1. Project Overview

The system retrieves relevant information from a document collection and uses it to generate context-grounded answers.

**Key features:**
- Document ingestion from local Markdown files.
- Character-based text chunking with overlap.
- TF-IDF retrieval using word unigrams and bigrams.
- Top-3 relevant chunk retrieval.
- Gemini-powered answer generation.
- Extractive fallback when Gemini is unavailable.
- Source attribution for retrieved chunks.
- Evaluation of retrieval Hit@3 and lexical faithfulness.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Language | Python |
| Retrieval | Scikit-learn TF-IDF |
| Text Processing | Python |
| Generation | Google Gemini API |
| Evaluation | Custom Python evaluation harness |
| Dataset | 24 Markdown documents |
| Test Set | 12 labelled questions |

## 3. System Architecture

```text
         Knowledge Base
         (24 Documents)
                |
                v
         Document Loading
                |
                v
          Text Chunking
          (Overlap-based)
                |
                v
          TF-IDF Indexing
                |
                v
           User Query
                |
                v
        Top-3 Chunk Retrieval
                |
                v
         Retrieved Context
                |
                v
       +--------------------+
       |                    |
       v                    v
  Gemini Generation   Extractive Fallback
       |                    |
       +---------+----------+
                 |
                 v
           Final Answer
                 |
                 v
          Retrieved Sources
```

## 4. Installation and Setup

**Prerequisites:** Python 3.10 or later.

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd rag-answer-quality-lab
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## 5. Gemini Configuration

Gemini integration is optional.

Create an API key through [Google AI Studio](https://aistudio.google.com/apikey).

Set it as an environment variable in Windows PowerShell:

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

On macOS/Linux:

```bash
export GEMINI_API_KEY="YOUR_API_KEY"
```

The application uses `gemini-3.5-flash-lite` by default.

If the API key is unavailable or a Gemini request fails, the application automatically switches to the extractive fallback.


## 6. Running the Application

Ask a question:

```bash
python run.py "What is the purpose of chunking in RAG?"
```

Change the number of retrieved chunks:

```bash
python run.py "What is retrieval hit-rate?" --top-k 5
```

The application returns:
- Generated answer.
- Generation mode.
- Retrieved source documents.
- Chunk identifiers and retrieval scores.

## 7. Running the Evaluation

Run the evaluation harness:

```bash
python eval/evaluate.py
```

The evaluation uses 12 labelled questions and measures:

**Retrieval Hit@3:** Checks whether at least one manually labelled relevant document appears among the top three retrieved document IDs.

**Faithfulness Proxy:** Measures the fraction of meaningful answer tokens that also occur in the retrieved context.

The evaluation generates:

- `eval/results.csv`
- `eval/results.md`

To run an offline evaluation without Gemini, remove the API key from the current PowerShell session:

```powershell
Remove-Item Env:GEMINI_API_KEY -ErrorAction SilentlyContinue
python eval/evaluate.py
```

## 8. Evaluation Summary

| Configuration | Retrieval Hit@3 | Faithfulness Proxy |
|---|---:|---:|
| Gemini mixed mode | 100.0% | 91.3% |
| Extractive fallback | 100.0% | 96.8% |

The Gemini evaluation contained 11 Gemini-generated answers and one fallback answer following a network-resolution error.

The offline evaluation used the extractive fallback for all 12 questions.

See [EVALUATION_REPORT.md](EVALUATION_REPORT.md) for detailed results and [FAILURE_ANALYSIS.md](FAILURE_ANALYSIS.md) for limitations and observed failures.

## 9. Project Structure

```text
rag-answer-quality-lab/
├── data/
│   └── docs/                 # 24 knowledge-base documents
├── eval/
│   ├── questions.json        # Labelled evaluation questions
│   ├── evaluate.py           # Evaluation harness
│   ├── results.csv           # Latest evaluation results
│   ├── results.md            # Latest evaluation summary
│   ├── results_gemini_mixed.csv
│   ├── results_gemini_mixed.md
│   ├── results_offline.csv
│   └── results_offline.md
├── src/
│   ├── __init__.py
│   └── rag.py                # Chunking, retrieval and generation
├── run.py                    # Application entry point
├── requirements.txt
├── README.md
├── EVALUATION_REPORT.md
└── FAILURE_ANALYSIS.md
```

## 10. Limitations

- TF-IDF relies on lexical similarity and may miss semantically related passages.
- Fixed-size chunking can separate related information.
- The faithfulness metric is a lexical-overlap proxy, not a semantic entailment evaluator.
- The evaluation dataset contains only 12 questions.
- Gemini generation depends on API availability and network connectivity.

See the failure analysis for proposed improvements.