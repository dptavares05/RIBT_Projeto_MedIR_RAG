import json
from pathlib import Path
p=Path(r"C:\Users\diogu\Documents\1uni\MEI\RIBT\RIBT_Projeto_MedIR_RAG\Milestone_3\Milestone_3_RAG.ipynb")
n=json.loads(p.read_text(encoding='utf-8'))
c=n['cells'][7]
s=''.join(c['source'])
old='bi_encoder = SentenceTransformer("pritamdeka/S-PubMedBert-MS-MARCO", device=device)'
new='bi_encoder = SentenceTransformer("pritamdeka/S-PubMedBert-MS-MARCO", device="cpu")'
if old not in s:
    raise SystemExit('target line not found; current line: '+[x for x in s.splitlines() if 'bi_encoder = SentenceTransformer' in x][0])
s=s.replace(old,new).replace('# 2. Dense FAISS','# 2. Dense FAISS (CPU para preservar VRAM para o gerador CUDA)')
c['source']=s.splitlines(True)
c['outputs']=[]
c['execution_count']=None
p.write_text(json.dumps(n,ensure_ascii=False,indent=1),encoding='utf-8')
print([x for x in s.splitlines() if 'bi_encoder = SentenceTransformer' in x][0])
