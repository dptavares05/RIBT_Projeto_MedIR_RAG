# MedIR-RAG

Biomedical information retrieval with BM25, dense embeddings, FAISS, and hybrid rank fusion.

This project was developed for the **Information Retrieval in Text Databases (RIBT)** course in the MSc in Computer Science and Engineering at the University of Évora.

The repository currently documents the retrieval stages of a planned Retrieval-Augmented Generation (RAG) pipeline. Milestone 2 focuses on comparing lexical retrieval, dense retrieval, FAISS index structures, and weighted hybrid retrieval on the official BioASQ 2b benchmark.

## Authors

- Diogo Tavares (`m78279`)
- Francisco Rodrigues (`m78024`)
- Saad Jamal (`d66980`)

## Project status

- Milestone 1: completed
- Milestone 2: completed
- Milestone 3: in development

The completed work covers biomedical document retrieval and evaluation. The next stage is the generation component of the RAG pipeline, including answer generation and, if pursued, QLoRA-based experiments.

## What the project does

The project compares several ways of retrieving relevant biomedical documents for a query:

- BM25 lexical retrieval
- Dense retrieval with bi-encoder models
- Exact and approximate nearest-neighbour search with FAISS
- Hybrid retrieval using weighted Reciprocal Rank Fusion (RRF)

The goal is to measure how lexical matching and semantic similarity behave on the same evaluation protocol, then test whether combining them improves retrieval quality.

## Evaluation protocol

Milestone 2 uses the official **BioASQ 2b Golden Files** rather than the smaller train/test split used in the first milestone.

The controlled evaluation includes:

- 500 official test queries
- 7,858 unique documents
- Documents built by aggregating snippets from the training and Golden files
- BM25, dense, and hybrid retrieval runs
- Evaluation with NDCG@5, NDCG@10, MRR@10, MAP, and Recall@100

The project also includes a controlled copy of the Milestone 1 BM25 pipeline. This makes it possible to compare the earlier baseline against the Milestone 2 systems on the same BioASQ 2b evaluation data.

## Retrieval methods

### BM25

The project uses BM25Okapi with `k1 = 0.6` and `b = 0.75`.

The Milestone 2 implementation tokenizes text with a regular expression, removes English stop words, scores documents with `rank_bm25`, and evaluates the top 300 retrieved candidates.

### Dense retrieval

Dense retrieval uses sentence-transformers with L2-normalized embeddings. With normalized vectors, inner product search corresponds to cosine similarity.

Three bi-encoder models were compared:

- `BAAI/bge-small-en-v1.5`
- `pritamdeka/S-PubMedBert-MS-MARCO`
- `NeuML/pubmedbert-base-embeddings`

### FAISS indexes

The project compares three FAISS index structures using `BAAI/bge-small-en-v1.5`:

- `IndexFlatIP` for exact inner-product search
- `IndexIVFFlat` for inverted-file approximate search
- `IndexHNSWFlat` for graph-based approximate search

The experiments examine the trade-off between ranking quality, search speed, and recall.

### Weighted hybrid RRF

Hybrid retrieval combines the BM25 and dense rankings with Reciprocal Rank Fusion.

The final weighted configuration uses:

```text
wBM25 = 0.5
wDense = 1.0
top_k = 300
```

The lower BM25 weight reduces the effect of lexical noise near the top of the ranking while preserving the coverage provided by lexical matching.

## Results

The table below shows the controlled evaluation on the 500 BioASQ 2b Golden queries and the 7,858-document corpus.

| System / model | NDCG@5 | NDCG@10 | MRR@10 | MAP | Recall@100 |
|---|---:|---:|---:|---:|---:|
| BM25 — Milestone 1 comparative copy | 0.6556 | 0.6361 | 0.8038 | 0.5470 | 0.8058 |
| BM25 — Milestone 2 baseline | 0.6752 | 0.6633 | 0.8167 | 0.5785 | 0.8369 |
| Dense FAISS — `BAAI/bge-small-en-v1.5` | 0.7556 | 0.7434 | 0.8843 | 0.6725 | 0.9058 |
| Hybrid RRF — BM25 + `BAAI/bge-small-en-v1.5` | **0.7599** | 0.7507 | 0.8807 | 0.6809 | 0.9163 |
| Dense FAISS — `pritamdeka/S-PubMedBert-MS-MARCO` | 0.7502 | 0.7420 | 0.8817 | 0.6782 | 0.9352 |
| Hybrid RRF — BM25 + `pritamdeka/S-PubMedBert-MS-MARCO` | 0.7575 | **0.7561** | 0.8699 | **0.6906** | **0.9475** |
| Dense FAISS — `NeuML/pubmedbert-base-embeddings` | 0.6598 | 0.6538 | 0.8046 | 0.5852 | 0.8983 |
| Hybrid RRF — BM25 + `NeuML/pubmedbert-base-embeddings` | 0.7120 | 0.7019 | 0.8410 | 0.6334 | 0.9286 |

The best overall configuration was the hybrid system using BM25 and `pritamdeka/S-PubMedBert-MS-MARCO`. It achieved a MAP of `0.6906`, an NDCG@10 of `0.7561`, and a Recall@100 of `0.9475`.

The `BAAI/bge-small-en-v1.5` hybrid system achieved the highest NDCG@5 at `0.7599`, while the biomedical encoder produced the best MAP, NDCG@10, and Recall@100 results.

## Main findings

- Dense retrieval outperformed both BM25 baselines on the controlled BioASQ 2b evaluation.
- The biomedical encoder fine-tuned for passage ranking performed better than the general-purpose and untuned biomedical alternatives on the main hybrid metrics.
- Weighted RRF performed better than uniform RRF in the final comparison.
- `IndexFlatIP` produced the strongest dense ranking results, while `IndexHNSWFlat` preserved high recall with approximate search.
- The hybrid systems benefited from combining exact lexical matches with semantic retrieval.

## Repository structure

```text
.
├── Milestone_1/
│   ├── notebooks and source files
│   └── Milestone 1 report
├── Milestone_2/
│   ├── notebooks and source files
│   └── Milestone 2 report
├── Milestone_3/
│   └── RAG generation work, when available
└── README.md
```

The exact files may change as the project develops. Each milestone directory contains the notebooks, code, and supporting material for that stage.

## Reports

- [Milestone 1 report](Milestone_1/Report.pdf)
- [Milestone 2 technical report](Milestone_2/RIBT_Milestone2_Report.pdf)

## Limitations

The results should be read in the context of the evaluation setup:

1. The 7,858-document corpus was built from snippets in the training and Golden files. It is not a complete collection of PubMed abstracts.
2. Some comparisons between the original Milestone 1 results and Milestone 2 use different preprocessing and evaluation implementations.
3. The project does not yet include formal statistical significance tests or detailed per-stage timing benchmarks.

## Next step

The next planned stage is to connect the retrieval pipeline to answer generation. This includes building the RAG generation flow and evaluating the generated answers against the BioASQ task requirements, as well as implementing QLoRA.
