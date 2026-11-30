# Milestone 2 — Recuperação Densa (FAISS) e Fusão Híbrida Ponderada (RRF)

Esta pasta contém o código, o relatório técnico, os conjuntos de dados e os resultados da **Milestone 2** do projeto **MedIR-RAG** sobre o benchmark biomédico **BioASQ Task B**.

## O que foi implementado
1. **Protocolo de Avaliação Controlado (*Golden Files*):**
   - Migração do *split* interno 80/20 para os cinco ficheiros oficiais de teste do BioASQ 2b (`2B1_golden.json` a `2B5_golden.json`, 500 *queries* avaliáveis).
   - Construção de um corpus partilhado de **7 858 documentos únicos** a partir da agregação dos *snippets* de treino (`BioASQ-trainingDataset2b.json`, 310 questões) e dos *Golden Files*, garantindo comparabilidade direta com a cópia da Milestone 1 (`../Milestone_1/milestone1_comparison_milestone2.ipynb`).
   - Reprodutibilidade fixada com `SEED = 13`.
2. **Baseline Lexical (BM25):**
   - `BM25Okapi` ($k_1 = 0.6$, $b = 0.75$) com tokenização via `re.findall(r"\b\w+\b", text.lower())`, remoção de *stopwords* e recuperação de `RETRIEVAL_DEPTH = 300` candidatos.
3. **Recuperação Densa com Bi-Encoders e FAISS (`FAISSDenseRetriever`):**
   - Embeddings normalizados em $L_2$ (`normalize_embeddings=True`) para equivalência entre Produto Interno e Similaridade de Cosseno.
   - **Comparação de modelos (com `IndexFlatIP`):**
     - `BAAI/bge-small-en-v1.5` (genérico)
     - `pritamdeka/S-PubMedBert-MS-MARCO` (biomédico afinado para recuperação)
     - `NeuML/pubmedbert-base-embeddings` (biomédico base)
   - **Comparação de estruturas de índice FAISS (com `BAAI/bge-small-en-v1.5`):**
     - `IndexFlatIP` (pesquisa exata)
     - `IndexIVFFlat` (`nlist=50`, `nprobe=10`)
     - `IndexHNSWFlat` (`M=32`, `efConstruction=64`, `efSearch=64`)
4. **Fusão Híbrida Ponderada (Weighted Hybrid RRF):**
   - Combinação de BM25 e Dense FAISS com $k = 60$, *pool* de `top_k = 300` candidatos pré-fusão e pesos assimétricos ($w_{\text{BM25}} = 0.5$, $w_{\text{Dense}} = 1.0$) para mitigar o ruído lexical no topo do *ranking*.

## Resultados

### Comparação de Modelos (`IndexFlatIP`) e Weighted Hybrid RRF

| Sistema / Modelo | NDCG@5 | NDCG@10 | MRR@10 | MAP | Recall@100 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| BM25 (M1 — cópia comparativa) | 0.6556 | 0.6361 | 0.8038 | 0.5470 | 0.8058 |
| BM25 (M2 — top-300) | 0.6752 | 0.6633 | 0.8167 | 0.5785 | 0.8369 |
| Dense FAISS (`BAAI/bge-small-en-v1.5`) | 0.7556 | 0.7434 | **0.8843** | 0.6725 | 0.9058 |
| Hybrid RRF (`BAAI/bge-small-en-v1.5`) | **0.7599** | 0.7507 | 0.8807 | 0.6809 | 0.9163 |
| Dense FAISS (`S-PubMedBert-MS-MARCO`) | 0.7502 | 0.7420 | 0.8817 | 0.6782 | 0.9352 |
| **Hybrid RRF (`S-PubMedBert-MS-MARCO`)** | 0.7575 | **0.7561** | 0.8699 | **0.6906** | **0.9475** |
| Dense FAISS (`NeuML/pubmedbert-base-embeddings`) | 0.6598 | 0.6538 | 0.8046 | 0.5852 | 0.8983 |
| Hybrid RRF (`NeuML/pubmedbert-base-embeddings`) | 0.7120 | 0.7019 | 0.8410 | 0.6334 | 0.9286 |

### Comparação de Estruturas de Índice FAISS (`BAAI/bge-small-en-v1.5`)

| Índice FAISS | Modo | NDCG@5 | NDCG@10 | MRR@10 | MAP | Recall@100 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `IndexFlatIP` | Dense | **0.7556** | **0.7434** | **0.8843** | **0.6725** | 0.9058 |
| `IndexFlatIP` | Hybrid RRF | **0.7599** | **0.7507** | **0.8807** | **0.6809** | 0.9163 |
| `IndexIVFFlat` | Dense | 0.7498 | 0.7365 | 0.8832 | 0.6588 | 0.8814 |
| `IndexIVFFlat` | Hybrid RRF | 0.7542 | 0.7422 | 0.8796 | 0.6670 | 0.9084 |
| `IndexHNSWFlat` | Dense | 0.7400 | 0.7279 | 0.8654 | 0.6614 | 0.8994 |
| `IndexHNSWFlat` | Hybrid RRF | 0.7419 | 0.7346 | 0.8602 | 0.6695 | **0.9311** |

## Como Executar
1. Instalar as dependências:
   ```bash
   pip install faiss-cpu sentence-transformers rank_bm25 pandas numpy torch tqdm nltk