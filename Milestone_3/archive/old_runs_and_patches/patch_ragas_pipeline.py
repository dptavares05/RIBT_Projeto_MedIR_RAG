import json
from pathlib import Path
p=Path(r"C:\Users\diogu\Documents\1uni\MEI\RIBT\RIBT_Projeto_MedIR_RAG\Milestone_3\Milestone_3_RAG.ipynb")
n=json.loads(p.read_text(encoding='utf-8'))
c=n['cells'][14]
s=''.join(c['source'])
old='''judge_pipe = pipeline(\n    "text-generation",\n    model=judge_model,\n    tokenizer=judge_tokenizer,\n    generation_config=judge_gen_config,\n    return_full_text=False,\n)'''
new='''# Transformers >= 4.57 already forwards the model generation config; passing it\n# again to pipeline causes _prepare_generation_config() to receive duplicates.\njudge_model.generation_config = judge_gen_config\njudge_pipe = pipeline(\n    "text-generation",\n    model=judge_model,\n    tokenizer=judge_tokenizer,\n    return_full_text=False,\n)'''
if old not in s: raise SystemExit('pipeline block not found')
c['source']=s.replace(old,new).splitlines(True); c['outputs']=[]; c['execution_count']=None
p.write_text(json.dumps(n,ensure_ascii=False,indent=1),encoding='utf-8')
print('patched RAGAS pipeline generation config')
