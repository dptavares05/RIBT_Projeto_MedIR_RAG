import json
from pathlib import Path
p=Path(r"C:\Users\diogu\Documents\1uni\MEI\RIBT\RIBT_Projeto_MedIR_RAG\Milestone_3\Milestone_3_RAG.ipynb")
n=json.loads(p.read_text(encoding='utf-8'))
c=n['cells'][7]
s=''.join(c['source'])
start=s.index('# 2. Dense FAISS')
end=s.index('# 3. Fus', start)
replacement='''# 2. Dense FAISS with the intended biomedical semantic encoder\n# Keep retrieval on CPU because the RTX 2050 has only 4 GB VRAM; CUDA is\n# reserved for the quantized generator and RAGAS judge.\nprint("A construir índice FAISS com S-PubMedBert-MS-MARCO...")\nbi_encoder = SentenceTransformer("pritamdeka/S-PubMedBert-MS-MARCO", device="cpu")\ndoc_embeddings = bi_encoder.encode(\n    df_corpus["text"].tolist(), batch_size=16, show_progress_bar=True, normalize_embeddings=True\n)\nfaiss_index = faiss.IndexFlatIP(doc_embeddings.shape[1])\nfaiss_index.add(np.array(doc_embeddings, dtype=np.float32))\nq_embeddings = bi_encoder.encode(\n    df_test_queries["query"].tolist(), show_progress_bar=False, normalize_embeddings=True\n)\nscores_dense, indices_dense = faiss_index.search(\n    np.array(q_embeddings, dtype=np.float32), RETRIEVAL_DEPTH\n)\nrun_faiss_dense = {}\nfor i, qid in enumerate(df_test_queries["qid"].tolist()):\n    run_faiss_dense[str(qid)] = {\n        doc_ids[doc_idx]: float(score)\n        for doc_idx, score in zip(indices_dense[i], scores_dense[i]) if doc_idx != -1\n    }\ndel bi_encoder, doc_embeddings, q_embeddings\ngc.collect()\nif torch.cuda.is_available():\n    torch.cuda.empty_cache()\n\n'''
s=s[:start]+replacement+s[end:]
c['source']=s.splitlines(True); c['outputs']=[]; c['execution_count']=None
p.write_text(json.dumps(n,ensure_ascii=False,indent=1),encoding='utf-8')
print('restored semantic PubMedBERT retrieval on CPU')
