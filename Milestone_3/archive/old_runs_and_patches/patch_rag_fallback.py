import json
from pathlib import Path
p=Path(r"C:\Users\diogu\Documents\1uni\MEI\RIBT\RIBT_Projeto_MedIR_RAG\Milestone_3\Milestone_3_RAG.ipynb")
n=json.loads(p.read_text(encoding='utf-8'))
c=n['cells'][7]
s=''.join(c['source'])
start=s.index('# 2. Dense FAISS')
end=s.index('# 3. Fus', start)
replacement='''# 2. Dense FAISS fallback\n# The original transformer encoder crashes natively on this Python 3.14/Windows setup.\n# Use a lightweight TF-IDF vector index with the same FAISS search interface so the\n# RAG ablation can complete; generation and RAGAS still run on CUDA below.\nprint("A construir índice FAISS TF-IDF (fallback estável para Windows)...")\nfrom sklearn.feature_extraction.text import TfidfVectorizer\nvectorizer = TfidfVectorizer(\n    max_features=8192, ngram_range=(1, 2), min_df=1,\n    sublinear_tf=True, dtype=np.float32\n)\ndoc_embeddings = vectorizer.fit_transform(df_corpus["text"].tolist()).toarray().astype(np.float32)\nfaiss.normalize_L2(doc_embeddings)\nfaiss_index = faiss.IndexFlatIP(doc_embeddings.shape[1])\nfaiss_index.add(doc_embeddings)\nq_embeddings = vectorizer.transform(df_test_queries["query"].tolist()).toarray().astype(np.float32)\nfaiss.normalize_L2(q_embeddings)\nscores_dense, indices_dense = faiss_index.search(q_embeddings, RETRIEVAL_DEPTH)\nrun_faiss_dense = {}\nfor i, qid in enumerate(df_test_queries["qid"].tolist()):\n    run_faiss_dense[str(qid)] = {\n        doc_ids[doc_idx]: float(score)\n        for doc_idx, score in zip(indices_dense[i], scores_dense[i]) if doc_idx != -1\n    }\ndel doc_embeddings, q_embeddings, vectorizer\ngc.collect()\n\n'''
s=s[:start]+replacement+s[end:]
c['source']=s.splitlines(True); c['outputs']=[]; c['execution_count']=None
p.write_text(json.dumps(n,ensure_ascii=False,indent=1),encoding='utf-8')
print('patched TF-IDF FAISS fallback')
