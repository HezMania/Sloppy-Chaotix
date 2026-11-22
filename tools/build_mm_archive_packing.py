"""Pack MM native resources into audited existing 4MB ROM gaps.

Input archives remain canonical generated/editable resources. Only derived row
slices and relocated assembly are emitted. No previous level data is rewritten.
"""
import argparse,hashlib,json,re,struct
from dataclasses import dataclass
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def packing_holes():
 layout=(ROOT/'32x/generated/mm-bank-layout.asm').read_text();used=int(re.search(r'^MMPackedBytes: equ (\d+)',layout,re.M)[1]);physical=int(re.search(r'^MMBankROM: equ \$([0-9A-Fa-f]+)',layout,re.M)[1],16)
 assert physical==int((ROOT/'artunc/MM Chaotix/BankROM.txt').read_text().strip(),16),('MM packed bank placement disagrees with archive owner',hex(physical))
 return ((0xDF200,0xF0000),(0x15B100,0x160000),(0x171500,0x180000),(physical+((used+3)&~3),0x200000),(0x3D3B00,0x3E0000),(0x3ECE00,0x3F8000),(0xF8000,0x100000))
HOLES=packing_holes()
@dataclass
class Atom:
 label:str
 lines:list
 size:int=0
 hole:int=-1
 address:int=0

def directives(lines):
 for line in lines:
  line=line.split(';',1)[0].strip()
  if ':' in line:line=line.split(':',1)[1].strip()
  if not line:continue
  yield line

def atom_size(lines):
 size=0
 for line in directives(lines):
  if line=='even':size=(size+1)&~1;continue
  m=re.fullmatch(r'incbin\s+"([^"]+)"',line,re.I)
  if m:size+=(ROOT/m[1]).stat().st_size;continue
  m=re.fullmatch(r'dc\.([bwl])\s+(.+)',line,re.I)
  if m:size+=dict(b=1,w=2,l=4)[m[1].lower()]*len(m[2].split(','));continue
  if re.match(r'equ\s+',line,re.I):continue
  raise ValueError(('Unsupported MM archive directive',line))
 return size

def parse(path):
 atoms=[];current=None
 for line in path.read_text().splitlines():
  if not line.strip() or line.lstrip().startswith(';'):continue
  m=re.match(r'^(\w+):',line)
  if m:
   if current:current.size=atom_size(current.lines);atoms.append(current)
   current=Atom(m[1],[line])
  else:
   assert current,('Unlabeled archive data',path,line)
   current.lines.append(line)
 if current:current.size=atom_size(current.lines);atoms.append(current)
 return atoms

def expr(s,symbols):
 s=re.sub(r'\$([0-9A-Fa-f]+)',lambda m:str(int(m[1],16)),s.strip())
 assert re.fullmatch(r'[\w\s+\-()]+',s),s
 names=re.findall(r'\b[A-Za-z_]\w*\b',s)
 for name in set(names):
  if name not in symbols:raise KeyError(name)
  s=re.sub(r'\b'+re.escape(name)+r'\b',str(symbols[name]),s)
 return eval(s,{'__builtins__':{}},{})

def relocated_bytes(atom,symbols):
 out=bytearray()
 for line in directives(atom.lines):
  if line=='even':out.extend(bytes(len(out)&1));continue
  m=re.fullmatch(r'incbin\s+"([^"]+)"',line,re.I)
  if m:out.extend((ROOT/m[1]).read_bytes());continue
  m=re.fullmatch(r'dc\.([bwl])\s+(.+)',line,re.I)
  if m:
   n=dict(b=1,w=2,l=4)[m[1].lower()]
   for item in m[2].split(','):out.extend((expr(item,symbols)&((1<<(n*8))-1)).to_bytes(n,'big'))
 return bytes(out)

def main(argv=None):
 ap=argparse.ArgumentParser();ap.add_argument('--verify-rom',type=Path);args=ap.parse_args(argv)
 from build_native_row_dictionaries import build
 build('MM',ROOT/'_inc/MM Archive.asm',ROOT/'_inc/MM Dictionary Archive.asm')
 sources=[ROOT/'_inc/MM Dictionary Archive.asm']
 for name in ('MM Scenery Archive.asm','MM SceneryArchive.asm'):
  p=ROOT/'_inc'/name
  if p.exists():sources.append(p)
 atoms=[a for p in sources for a in parse(p)]
 raw=(ROOT/'artunc/MM Shared Rows.bin').read_bytes()
 for name in ('bbz','ssz','aa'):
  file=f'32x/generated/boss-{name}-object-bank-packed.bin'
  atoms.append(Atom('CB_Bank_'+name,[f'CB_Bank_{name}: incbin "{file}"'],(ROOT/file).stat().st_size))
 aliases=[a for a in atoms if not a.size];data=[a for a in atoms if a.size]
 remaining=[b-a for a,b in HOLES];groups=[[] for _ in HOLES]
 for a in sorted(data,key=lambda a:(-a.size,a.label)):
  options=[(remaining[i]-((a.size+1)&~1),i) for i in range(len(HOLES)) if remaining[i]>=((a.size+1)&~1)]
  if not options:raise ValueError(('MM archive exceeds audited ROM gaps',a.label,a.size,remaining,sum(a.size for a in data),sum(b-a for a,b in HOLES)))
  _,i=min(options);a.hole=i;a.address=HOLES[i][1]-remaining[i];groups[i].append(a);remaining[i]-=(a.size+1)&~1
 symbols={a.label:a.address for a in data};symbols['MM_SharedRows']=symbols['MM_DictChunk_0']
 pending=aliases[:]
 while pending:
  progress=False
  for a in pending[:]:
   line=next(directives(a.lines));assert line.startswith('equ '),(a.label,line)
   try:value=expr(line[4:],symbols)
   except KeyError:continue
   symbols[a.label]=value;pending.remove(a);progress=True
  assert progress,('Unresolved MM aliases',[a.label for a in pending])
 prefixes={}
 for prefix,symbol in (('aa','AA'),('ssz','SSZ'),('mm','MM')):
  directory=ROOT/'32x/generated';layout=(directory/f'{prefix}-bank-layout.asm').read_text();length=int(re.search(r'^'+symbol+r'PackedBytes: equ (\d+)',layout,re.M)[1]);bank=(directory/f'{prefix}-object-bank.bin').read_bytes();assert len(bank)==64576 and int.from_bytes(bank[28:32],'big')==length
  packed=bank[:length];(directory/f'{prefix}-object-bank-packed.bin').write_bytes(packed);prefixes[prefix]={'bytes':length,'sha256':hashlib.sha256(packed).hexdigest(),'resident_copy_bytes':64576,'tail_zero_required':False,'runtime_protected_bytes':int(re.search(r'^MMRuntimeBytes: equ (\d+)',layout,re.M)[1]) if prefix=='mm' else length,'contract':'Each bank transition clears decoded source/count/end and mirror IDs. Every allocation overwrites all decoded bytes before a cache hit can reference it; copied trailing ROM bytes are uninitialized scratch only.'}
 image=args.verify_rom.read_bytes() if args.verify_rom else None
 report={'resident_bank_prefixes':prefixes,'sources':[str(p.relative_to(ROOT)) for p in sources],'total_bytes':sum(a.size for a in data),'capacity_bytes':sum(b-a for a,b in HOLES),'row_atoms':len(raw)//512,'row_source_sha256':hashlib.sha256(raw).hexdigest(),'holes':[],'atoms':[],'aliases':{a.label:symbols[a.label] for a in aliases}}
 for i,(start,end) in enumerate(HOLES):
  lines=['; Derived MM native resource packing. Regenerate with build_mm_archive_packing.py.',f'        if *<>${start:06X}',f'        inform 3,"MM Packed {i+1} start changed"','        endc']
  if i==0:
   lines+=[]
   for a in aliases:lines+=a.lines
  for a in groups[i]:
   for line in a.lines:
    m=re.match(r'^(\s*dc\.[bwl]\s+)(.*)',line,re.I)
    if m:
     values=m[2].split(',')
     for j in range(0,len(values),4):lines.append(m[1]+','.join(values[j:j+4]))
    else:lines.append(line)
   lines.append('        even')
   expected=relocated_bytes(a,symbols);assert len(expected)==a.size,(a.label,a.size,len(expected))
   entry={'label':a.label,'start':a.address,'end':a.address+a.size,'bytes':a.size,'hole':i+1,'sha256':hashlib.sha256(expected).hexdigest()};report['atoms'].append(entry)
   if args.verify_rom:
    actual=image[a.address:a.address+a.size];assert actual==expected,('MM packed ROM mismatch',a.label,hex(a.address),len(actual),a.size)
  lines +=[f'MM_Packed{i+1}End:',f'        if *>${end:06X}',f'        inform 3,"MM Packed {i+1} exceeds audited ROM hole"','        endc']
  assert max(map(len,lines))<=240,('MM generated assembler line exceeds safe bound',i,max(map(len,lines)))
  (ROOT/f'_inc/MM Packed {i+1}.asm').write_text('\n'.join(lines)+'\n')
  report['holes'].append({'include':f'_inc/MM Packed {i+1}.asm','start':start,'limit':end,'used':end-start-remaining[i],'free':remaining[i]})
 if args.verify_rom:report.update(verified_rom=str(args.verify_rom),verified_rom_sha256=hashlib.sha256(image).hexdigest())
 out=ROOT/'exports/Marina Madness/archive-packing.json';out.write_text(json.dumps(report,indent=2)+'\n')
 print('Packed MM native resources:',report['total_bytes'],'/',report['capacity_bytes'],'bytes;',len(data),'atoms;',sum(remaining),'free')
 return report
if __name__=='__main__':main()
