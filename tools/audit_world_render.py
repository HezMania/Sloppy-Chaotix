import json,struct,hashlib,itertools,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from build_32x_cttz import lz4_encode
R=Path(__file__).resolve().parents[1];O=R/'exports/World Entrance';S=json.loads((O/'sprites.json').read_text());rom=(R.parent/'chaotix-master/out/chaotix.32x').read_bytes()
def at(a):return a-(0x880000 if a<0x900000 else 0x700000)
def w(a):return struct.unpack_from('>h',rom,at(a))[0]
def words(a,n):return list(struct.unpack_from('>'+str(n)+'H',rom,at(a)))
base=S.get('palette555')
if base is None:
 state=(O/'chaotix-original.state').read_bytes();p=12
 while p+5<len(state):
  k,n=struct.unpack_from('<BI',state,p);p+=5
  if k==38:base=list(struct.unpack_from('<256H',state,p));break
  p+=n
assert len(base)==256
ranges=[]
for kind in range(5):
 a=0x9bc0f6+kind*2;dest,count=rom[at(a+w(a)):at(a+w(a))+2];ranges.append((dest,count))
def small(p,kind,clear):
 a=0x9bc190+kind*2+(16 if clear else 0);data=words(a+w(a),ranges[kind][1]);d,n=ranges[kind];p[d:d+n]=data
states=[]
for zone in range(5):
 for mask in range(32 if zone==1 else 1):
  p=base.copy()
  if zone in(0,2):p[60:92]=words(0x9bc110,32);p[96:128]=words(0x9bc150,32)
  else:
   for kind in range(5):small(p,kind,zone!=1 or bool(mask>>kind&1))
  states.append((zone,mask,p))
used=set()
for bank in range(88,95):
 for f in S['banks'][str(bank)]:used.update(bytes.fromhex(f['pixels']))
used.discard(0)
signatures={i:tuple(p[i]for z,m,p in states)for i in range(1,256)}
allkeys=set(signatures.values());lowerkeys={signatures[i]for i in used};bothkeys={signatures[i+off]for i in used for off in(0,128)if i+off<256}
# Original thumbnail selection: flags4 for93, flags0 for92.
thumbused={v+(128 if bank==93 else 0)for bank in(92,93)for f in S['banks'][str(bank)]for v in bytes.fromhex(f['pixels'])if v}
machineused={v for bank in(88,89,90,91,94)for f in S['banks'][str(bank)]for v in bytes.fromhex(f['pixels'])if v};actualguess=machineused|thumbused
stats=[]
for bank in range(88,95):
 frames=S['banks'][str(bank)];raw=sum(f['width']*f['height']for f in frames);packed=sum(len(lz4_encode(bytes.fromhex(f['pixels'])))for f in frames);stats.append(dict(bank=bank,raw=raw,lz4=packed,frame_count=len(frames)))
report=dict(reference_sha256=hashlib.sha256(rom).hexdigest(),palette_ranges=ranges,palette_state_count=len(states),all256_unique_signatures=len(allkeys),lower_raw_used_signatures=len(lowerkeys),all_flags0_4_signatures=len(bothkeys),estimated_actual_signatures=len({signatures[i]for i in actualguess}),estimated_actual_source_indices=sorted(actualguess),states=[dict(zone=z,clear_mask=m,words=p)for z,m,p in states],bank_storage=stats)
(O/'palette-program-audit.json').write_text(json.dumps(report,indent=2)+'\n');print({k:v for k,v in report.items()if k not in('states','estimated_actual_source_indices')})
