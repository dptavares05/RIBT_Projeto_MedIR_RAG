# Projeto MedIR-RAG — Recuperação de Informação em Bases de Texto (RIBT)

Repositório dedicado ao projeto **MedIR-RAG**, desenvolvido no âmbito da unidade curricular de **Recuperação de Informação em Bases de Texto (RIBT)** do Mestrado em Engenharia Informática da Universidade de Évora.

**Autores:**
- Diogo Tavares (`m78279`)
- Francisco Rodrigues (`m78024`)
- Saad Jamal (`d66980`)

## Objetivos do Projeto
Desenvolvimento, afinação e avaliação experimental de um pipeline completo de Recuperação de Informação Multiestágio integrado com Geração Fundamentada (*Retrieval-Augmented Generation* — RAG) sobre a coleção biomédica **BioASQ (Task B)**.

## Estrutura do Repositório
- **[Milestone 1](./Milestone_1)** — *Concluída*: Indexação, baselines lexicais (BM25 em Pyserini/Lucene e Python com matriz esparsa), avaliação tradicional com `pytrec_eval` e notebook comparativa controlada sobre os *Golden Files*.
- **[Milestone 2](./Milestone_2)** — *Concluída*: Recuperação densa com *Bi-Encoders* e **FAISS** (`IndexFlatIP`, `IndexIVFFlat`, `IndexHNSWFlat`), comparação de modelos genéricos vs. biomédicos e fusão híbrida ponderada (**Weighted Hybrid RRF**) sobre os *Golden Files* oficiais do BioASQ 2b.
- **Milestone 3** — *Por iniciar*: Pipeline RAG, quantização QLoRA e avaliação de geração.

## Principais Resultados (BioASQ 2b — 500 *Golden Queries*, 7 858 Documentos)

| Sistema / Modelo | NDCG@5 | NDCG@10 | MRR@10 | MAP | Recall@100 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| BM25 (M1 — cópia comparativa, `pytrec_eval`) | 0.6556 | 0.6361 | 0.8038 | 0.5470 | 0.8058 |
| BM25 (M2 — `rank_bm25`, top-300) | 0.6752 | 0.6633 | 0.8167 | 0.5785 | 0.8369 |
| Dense FAISS (`BAAI/bge-small-en-v1.5`) | 0.7556 | 0.7434 | **0.8843** | 0.6725 | 0.9058 |
| Hybrid RRF (BM25 + `BAAI/bge-small-en-v1.5`) | **0.7599** | 0.7507 | 0.8807 | 0.6809 | 0.9163 |
| Dense FAISS (`S-PubMedBert-MS-MARCO`) | 0.7502 | 0.7420 | 0.8817 | 0.6782 | 0.9352 |
| **Hybrid RRF (BM25 + `S-PubMedBert-MS-MARCO`)** | 0.7575 | **0.7561** | 0.8699 | **0.6906** | **0.9475** |

## Relatórios
- **[Milestone 1](./Milestone_1/Report.pdf)**
- **[Milestone 1](./Milestone_1/RIBT_Milestone2_Report.pdf)**
