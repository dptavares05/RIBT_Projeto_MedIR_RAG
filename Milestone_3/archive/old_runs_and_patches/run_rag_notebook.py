import json, sys, io, os, traceback, contextlib, time
from pathlib import Path
os.environ.setdefault('MPLBACKEND','Agg')
nb_path=Path(sys.argv[1])
out_path=Path(sys.argv[2])
nb=json.loads(nb_path.read_text(encoding='utf-8'))
from IPython.display import display
ns={'__name__':'__main__','display':display}
count=0
for i,cell in enumerate(nb.get('cells', [])):
    if cell.get('cell_type')!='code':
        continue
    count += 1
    src=''.join(cell.get('source',[]))
    lines=[]
    for line in src.splitlines(True):
        s=line.lstrip()
        if s.startswith('%pip') or s.startswith('%conda'):
            lines.append("print('Skipping notebook package-install magic; dependencies are already installed.')\n")
        elif s.startswith('!'):
            lines.append("print('Skipping shell magic:', "+repr(s[1:].strip())+")\n")
        else:
            lines.append(line)
    src=''.join(lines)
    stdout,stderr=io.StringIO(),io.StringIO()
    t0=time.time()
    print(f'=== CELL {i} START ===', flush=True)
    try:
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            exec(compile(src, f'<cell {i}>', 'exec'), ns)
        cell['execution_count']=count
        outs=[]
        if stdout.getvalue(): outs.append({'name':'stdout','output_type':'stream','text':stdout.getvalue()})
        if stderr.getvalue(): outs.append({'name':'stderr','output_type':'stream','text':stderr.getvalue()})
        cell['outputs']=outs
        print(stdout.getvalue(), end='')
        print(stderr.getvalue(), end='', file=sys.stderr)
        print(f'=== CELL {i} OK ({time.time()-t0:.1f}s) ===', flush=True)
    except Exception as e:
        cell['execution_count']=count
        tb=traceback.format_exc()
        outs=[]
        if stdout.getvalue(): outs.append({'name':'stdout','output_type':'stream','text':stdout.getvalue()})
        if stderr.getvalue(): outs.append({'name':'stderr','output_type':'stream','text':stderr.getvalue()})
        outs.append({'output_type':'error','ename':type(e).__name__,'evalue':str(e),'traceback':tb.splitlines()})
        cell['outputs']=outs
        print(stdout.getvalue(), end='')
        print(stderr.getvalue(), end='', file=sys.stderr)
        print(tb, file=sys.stderr)
        nb['metadata'].setdefault('execution_summary',{})['failed_cell']=i
        nb['metadata']['execution_summary']['error']=str(e)
        out_path.write_text(json.dumps(nb,ensure_ascii=False,indent=1),encoding='utf-8')
        sys.exit(1)
nb.setdefault('metadata',{})['execution_summary']={'status':'completed','code_cells':count}
out_path.write_text(json.dumps(nb,ensure_ascii=False,indent=1),encoding='utf-8')
print(f'WROTE {out_path}', flush=True)

