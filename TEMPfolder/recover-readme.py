import json,re,ast,textwrap,traceback
from pathlib import Path
rows=json.loads(Path('TEMPfolder/readme-recovery-events.json').read_text())
initial=json.loads(json.loads(Path('TEMPfolder/readme-recovery-first-output.json').read_text())['output'][1]['text'])['output'].replace('\r\n','\n').replace('\r','');doc='\n'.join(initial.splitlines()[:114])+'\n'
class VPath:
 def __init__(self,path):self.path=str(path).replace('\\','/')
 def read_text(self,*a,**kw):return doc if self.path.lower().endswith('32x/readme.md')else''
 def read_bytes(self):return self.read_text().encode('cp1252',errors='replace')
 def write_text(self,s,*a,**kw):
  global doc
  if self.path.lower().endswith('32x/readme.md'):doc=s.replace('\r\n','\n').replace('\r','')
 def write_bytes(self,s):self.write_text(s.decode('cp1252'))
 def __truediv__(self,s):return VPath(self.path+'/'+str(s))
 def __str__(self):return self.path

def readme_path(node):
 if not isinstance(node,ast.Assign):return False
 value=node.value
 return isinstance(value,(ast.Call,ast.BinOp))and'32x/README.md'in ast.unparse(value).replace('\\\\','/') and (isinstance(value,ast.BinOp)or ast.unparse(value.func).endswith('Path'))
def parse_cmds(inp):
 return [json.loads(m[1])if m[1][0]=='"'else m[1][1:-1]for m in re.finditer(r'\bcmd\s*:\s*("(?:\\.|[^"\\])*"|`(?:\\.|[^`])*`)',inp,re.S)]
def patch_code(inp):
 out=[]
 for m in re.finditer(r'apply_patch\(("(?:\\.|[^"\\])*"|`(?:\\.|[^`])*`)',inp,re.S):
  try:out.append(json.loads(m[1])if m[1][0]=='"'else m[1][1:-1])
  except:pass
 return out

def apply_patch(patch):
 global doc
 changed=False
 blocks=re.split(r'(?=\*\*\* (?:Update|Add|Delete) File: )',patch)
 for block in blocks:
  if not block.startswith('*** '):continue
  head=block.splitlines()[0]
  if not head.lower().endswith('32x/readme.md'):continue
  body=block.splitlines()[1:]
  if head.startswith('*** Add'):
   doc='\n'.join(l[1:]for l in body if l.startswith('+'))+'\n';changed=True;continue
  for hunk in re.split(r'^@@[^\n]*\n','\n'.join(body)+'\n',flags=re.M)[1:]:
   old=[];new=[]
   for line in hunk.splitlines():
    if line.startswith('*** '):break
    if line.startswith((' ','-')):old.append(line[1:])
    if line.startswith((' ','+')):new.append(line[1:])
   before='\n'.join(old);after='\n'.join(new)
   if before and before in doc:doc=doc.replace(before,after,1);changed=True
   else:raise ValueError('patchcontextmissing '+repr(before[:85]))
 return changed

log=[]
for i,e in sorted(enumerate(rows),key=lambda x:x[1]['time']or''):
 if e['time']<='2026-11-07T03:02:28.629Z' or e['time']>='2026-11-15T05:24:24.628Z':continue
 before=doc;action=[]
 try:
  for patch in patch_code(e['text']):
   if '32x/README.md'in patch:action.append(('patch',apply_patch(patch)))
  for cmd in parse_cmds(e['text']):
   m=re.search(r"@'\r?\n(.*?)\r?\n'@",cmd,re.S)
   if not m:continue
   if 'Add-Content 32x/README.md'in cmd:
    doc+=m[1]+'\n';action.append(('shellappend',True));continue
   if '| python'not in cmd and '\npython 'not in cmd:continue
   code=m[1];tree=ast.parse(code);nodes=tree.body;start=None;end=len(nodes)
   for j,node in enumerate(nodes):
    if readme_path(node):start=j;break
    if isinstance(node,ast.For)and'32x/README.md'in ast.unparse(node.iter):start=j;end=j+1;break
   if start is not None:
    selected=[]
    for node in nodes[max(0,start-2):start]:
     if isinstance(node,ast.Assign)and all(isinstance(t,ast.Name)for t in node.targets)and isinstance(node.value,(ast.Constant,ast.JoinedStr)):selected.append(node)
    for node in nodes[start:end]:
     if node is not nodes[start] and isinstance(node,ast.Assign) and isinstance(node.value,ast.Call) and ast.unparse(node.value.func).endswith('Path') and not readme_path(node):break
     selected.append(node)
    ns={'Path':VPath,'root':VPath('.'),'ROOT':VPath('.'),'json':json,'re':re,'print':lambda*a,**k:None}
    exec(compile(ast.fix_missing_locations(ast.Module(body=selected,type_ignores=[])),'recovered-doc-edit','exec'),ns);action.append(('python',True))
 except Exception as ex:action.append(('ERROR',str(ex)))
 if action or doc!=before:log.append(dict(index=i,time=e['time'],action=action,before=len(before),after=len(doc)))
Path('TEMPfolder/README-recovered.md').write_bytes(doc.encode('cp1252',errors='replace'))
Path('TEMPfolder/readme-recovery-report.json').write_text(json.dumps(log,indent=2),encoding='utf-8')
print('Recovered',len(doc),'chars',len(doc.splitlines()),'lines')
for r in log:print(r['index'],r['action'],r['before'],r['after'])
