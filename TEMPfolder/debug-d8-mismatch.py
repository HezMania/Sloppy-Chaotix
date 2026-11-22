from pathlib import Path
p=Path('TEMPfolder/fit-d8-uniform-centers.py');s=p.read_text();s=s.replace("if n:fail.append((s,n,len(out),len(e)))","if n:\n  fail.append((s,n,len(out),len(e)))\n  if s==258:\n   from collections import Counter\n   bad=[k for k in out.keys()|e.keys()if out.get(k,0)!=e.get(k,0)]\n   print('ERRORXS',Counter(x for x,y in bad),'YS',Counter(y for x,y in bad))")
Path('TEMPfolder/d8-error-spatial.py').write_text(s)
