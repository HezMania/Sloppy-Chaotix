"""Actual SH2 CaptureObjects expansion, isolated correctness (not timing)."""
import ctypes as C,hashlib,itertools,json,os,re,struct,subprocess
from pathlib import Path
import test_spring2 as f
from test_cttz_cache_sh2 import chunks,swapped
R=Path(__file__).resolve().parents[1]

def main():
 name=os.environ.get('BOSS_CAPTURE_ENCOUNTER','cttz');assert name in('bbz','ssz','cttz')
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 def lab(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
 n=f.Native('auto',executor_address=0xa600);c=n.c
 c.dll.retro_serialize_size.restype=C.c_size_t;length=c.dll.retro_serialize_size();buf=C.create_string_buffer(length);assert c.dll.retro_serialize(buf,length)
 initial=bytes(buf.raw);parts=chunks(initial);off,amount=parts[36];base=swapped(initial[off:off+amount])
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();bank_at=f.address('CB_Bank_'+name)
 bank=image[bank_at:bank_at+struct.unpack_from('>I',image,bank_at+28)[0]];bg=lab('BGTexture')&0x3ffff
 symbols=Path(str(Path(os.environ['ENGINE_TEST_ROM']).with_suffix(''))+'-symbols')
 rows=json.loads((symbols/f'boss-{name}-compounds.json').read_text())['catalogue']if name in('cttz','ssz')else[]
 if name=='ssz':
  report=json.loads((symbols/'boss-ssz-render-source.json').read_text())
  retail=(R.parent/'chaotix-master/out/chaotix.32x').read_bytes()
  for row in rows:
   address=int(row['source_address'],0);at=address-(0x880000 if address<0x900000 else 0x700000)
   original=[list(v)for v in struct.iter_unpack('>bbBB',retail[at:at+len(row['original'])*4])]
   assert original==row['original'],'SSZ retail tuple provenance mismatch'
   mapped=[]
   for dy,dx,frame,flags in original:
    model=report['frame_ids'].get(f'86:{frame}')
    if model is not None:
     mapped.append([dy,dx,model,flags&127])
     if frame==34:mapped.append([dy,dx,report['frame_ids']['2086:0'],flags&127])
   if mapped:mapped[-1][3]|=128
   assert mapped==row['mapped']
   assert all(0<=v[2]<struct.unpack_from('>I',bank,16)[0]for v in mapped),'SSZ immutable model bound'
 bbz_static=name=='bbz'and 'compound_static_ids'in json.loads((symbols/'boss-bbz-render-source.json').read_text())
 if bbz_static:
  retail=(R.parent/'chaotix-master/out/chaotix.32x').read_bytes()
  suffix=[list(v)for v in struct.iter_unpack('>bbBB',retail[0x33464:0x33484])]
  pair=[list(v)for v in struct.iter_unpack('>bbBB',retail[0x2d21d4:0x2d21dc])]
  rows=[dict(id=i,mapped=suffix[i:])for i in range(8)]+[dict(id=8,mapped=pair)]
  if 'long_list'in json.loads((symbols/'boss-bbz-render-source.json').read_text())['compound_static_ids']:
   rows.append(dict(id=9,mapped=[list(v)for v in struct.iter_unpack('>bbBB',retail[0x2d21b4:0x2d21dc])]))
 canary_checks=''.join(' mov r%d,r0\n cmp/eq #57,r0\n bf Fail\n'%i for i in range(7,15))
 program=f''' org $0603F200
 mov.w #$F0,r0
 ldc r0,sr
 mov.l #$FFFFFE92,r0
 mov #$11,r1
 mov.b r1,@r0
 mov.l #${lab('StageMaskSpace'):X},r6
Loop:
 mov.l @r6+,r4
 tst r4,r4
 bt Done
 mov.l #${lab('ObjectCommittedCount'):X},r0
 mov.l r4,@r0
 mov.l #${lab('ObjectCommitted'):X},r1
 mov.l #${lab('ObjectFrame'):X},r2
 mov.w #384,r3
Copy:
 mov.w @r6+,r0
 mov.w r0,@r1
 add #2,r1
 mov.l #$A5A5,r0
 mov.w r0,@r2
 add #2,r2
 dt r3
 bf Copy
 mov #57,r7
 mov r7,r8
 mov r7,r9
 mov r7,r10
 mov r7,r11
 mov r7,r12
 mov r7,r13
 mov r7,r14
 mov #67,r0
 lds r0,macl
 mov #71,r0
 lds r0,mach
 mov.l #${lab('CaptureObjects'):X},r0
 jsr @r0
 nop
Returned:
 tst r3,r3
 bf Fail
 sts pr,r0
 mov.l #Returned,r3
 cmp/eq r3,r0
 bf Fail
 mov r15,r0
 mov.l #$0603FF00,r3
 cmp/eq r3,r0
 bf Fail
 sts mach,r0
 cmp/eq #71,r0
 bf Fail
 mov #0,r3
 sts macl,r0
 cmp/eq #67,r0
 bf Fail
 tst r3,r3
 bf Fail
 tst r4,r4
 bf Fail
 mov.l #${lab('ObjectFrame')+768:X},r0
 cmp/eq r2,r0
 bf Fail
 {canary_checks}
 mov.l #${lab('ObjectFrameCount'):X},r0
 mov.l @r0,r0
 mov.l @r6+,r1
 cmp/eq r0,r1
 bf Fail
 mov.l #${lab('ObjectFrame'):X},r2
 mov.w #384,r3
Compare:
 mov.w @r6+,r0
 mov.w @r2+,r1
 cmp/eq r0,r1
 bf Fail
 dt r3
 bf Compare
 bra Loop
 nop
Done:
 mov #1,r1
 bra Save
 nop
Fail:
 mov #-1,r1
Save:
 mov.l #$0603F6E0,r0
 mov.l r1,@r0
 mov.l r6,@(4,r0)
Halt:bra Halt
 nop
 lits
'''
 stem=R/f'TEMPfolder/compound-sh2-{os.getpid()}';stem.with_suffix('.asm').write_text(program)
 p=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(stem.with_suffix('.asm').relative_to(R))+','+str(stem.with_suffix('.bin').relative_to(R))+',,'+str(stem.with_suffix('.lst').relative_to(R))],cwd=R,capture_output=True);assert not p.returncode,p.stdout+p.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<0x400
 text=stem.with_suffix('.lst').read_text();halt=int(re.search(r'^([0-9A-F]+)[^\n]*\bHalt:',text,re.M)[1],16)
 cases=[]
 def add(records,expected):
  src=b''.join(struct.pack('>3H',*v)for v in records);dst=b''.join(struct.pack('>3H',*v)for v in expected)
  cases.append(struct.pack('>I',len(records))+src.ljust(768,b'\x6d')+struct.pack('>I',len(expected))+dst.ljust(768,b'\xa5'))
 for row,flip,scale,origin in itertools.product(rows,range(4),((256,256),(0,0),(384,128)),((0xfff4,0x1234),(0x7fff,0x8000))):
  sx,sy=(v or 256 for v in scale);explicit=(sx,sy)!=(256,256);N=len(row['mapped'])*(2 if explicit else 1)
  if N<2:continue
  node=[(scale[0],scale[1],0xc003|(row['id']<<3)),(*origin,0xccff|(flip<<8))]+[(0xaaaa,0xbbbb,0)]*(N-2)
  expected=[]
  for dy,dx,model,flags in row['mapped']:
   if explicit:expected.append((sx,sy,0xc001))
   dx=dx if dx<128 else dx-256;dy=dy if dy<128 else dy-256
   expected.append(((origin[0]+(-dx if flip&1 else dx))&65535,(origin[1]+(-dy if flip&2 else dy))&65535,0xcc80|(((flip^flags)&3)<<8)|model))
  for prefix in (0,128-N):
   before=[(10,20,0xc482)]*prefix
   add(before+node,before+expected)
  if name=='ssz':
   truncated=node[:-1]
   add(truncated,[v for v in truncated if v[2]])
   after=[(30,40,0xc487),(256,256,0xc001),(50,60,0xc483)]
   add(node+after,expected+after)
 depths=range(8)if name=='bbz'else(0,)
 origins=((0,0),(0xfff4,0x1234),(0x7fff,0x8000),(65535,65535),(256,320))if name=='bbz'else((0xfff4,0x1234),(0x7fff,0x8000))
 for flip,scale,origin,depth in itertools.product(range(4)if name!='ssz'else(),((256,256),(0,0),(384,128)),origins,depths):
  sx,sy=(v or 256 for v in scale);explicit=(sx,sy)!=(256,256);N=(10 if name=='bbz'else 7)*(2 if explicit else 1)
  if name=='bbz':
   tuples=list(zip((0,1,127,-128,-1,64,-64,0,-1,-128),(0,-1,-128,127,1,-64,64,-128,127,-1),(23,23,24,24,24,24,26,26,25,25),(0,1,0,1,2,3,0,1,0,129)))
  else:tuples=[(dy,dx,23,128 if i==6 else 0)for i,(dy,dx)in enumerate(((-128,127),(127,-128),(-1,1),(1,-1),(0,0),(64,-64),(-64,64)))]
  payload=struct.pack('>6H',*scale,0xc3fb,*origin,0xc4ff|(flip<<8)|(depth<<11))+bytes(v&255 for row in tuples for v in row)
  payload=payload.ljust(N*6,b'\x6d');node=list(struct.iter_unpack('>3H',payload));expected=[]
  for dy,dx,model,flags in tuples:
   if explicit:expected.append((sx,sy,0xc001))
   expected.append(((origin[0]+(-dx if flip&1 else dx))&65535,(origin[1]+(-dy if flip&2 else dy))&65535,0xc480|(((flip^flags)&3)<<8)|(depth<<11)|model))
  for prefix in (0,128-N):
   before=[(10,20,0xc482)]*prefix
   add(before+node,before+expected)
 # Invalid catalogue and truncated reservations must retain ordinary nonzero records.
 for ident in (((10,31,32,126,127)if bbz_static else(0,1,31,32,126,127))if name=='bbz'else(range(24,128)if name=='ssz'else(32,127))):
  records=[(256,256,0xc003|(ident<<3)),(0,0,0xc4ff)];add(records,records)
 if name=='ssz':
  for model in(47,126,127):
   records=[(10,20,0xc480|model),(30,40,0xc482)];add(records,records)
 total=0
 for start in range(0,len(cases),12):
  commands=b''.join(cases[start:start+12])+bytes(4);assert len(commands)<22016
  ram=bytearray(base);ram[bg:bg+len(bank)]=bank
  struct.pack_into('>I',ram,lab('ObjectArtBank')&0x3ffff,dict(bbz=10,ssz=11,cttz=13)[name])
  prefix=lab('StageMaskSpace')&0x3ffff;ram[prefix:prefix+len(commands)]=commands
  ram[0x3f200:0x3f200+len(code)]=code;ram[0x3f6e0:0x3f6e8]=bytes(8)
  state=bytearray(initial);state[off:off+amount]=swapped(ram)
  for kind,pc,sp in ((26,0x0603f200,0x0603ff00),(29,halt,0x0603fb00)):
   at,_=parts[kind];struct.pack_into('<I',state,at+60,sp);struct.pack_into('<I',state,at+64,pc);struct.pack_into('<I',state,at+68,pc);struct.pack_into('<I',state,at+76,0xf0)
  assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),len(state));c.run(4);assert c.dll.retro_serialize(buf,length)
  at,sz=chunks(buf.raw)[36];actual=swapped(buf.raw[at:at+sz]);result,cursor=struct.unpack_from('>2I',actual,0x3f6e0)
  if result!=1:
   (R/'TEMPfolder/compound-capture-failure.ram').write_bytes(actual)
   (R/'TEMPfolder/compound-capture-failure.state').write_bytes(buf.raw)
  assert result==1,('Actual SH2 capture mismatch',start,result,hex(cursor))
  total+=len(cases[start:start+12])
 report=dict(passed=True,encounter=name,actual_sh2_cases=total,catalogues=len(rows),all_flips=True,zero_unity_nonunity_scales=True,word_wrap_origins=True,exact128_capacity=True,full768_output_bytes=True,return_pr_sp_r2_gpr_macl_mach=True,performance_not_established=True,bank_sha256=hashlib.sha256(bank).hexdigest())
 (R/f'32x/generated/test-boss-compound-capture-sh2-{name}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
if __name__=='__main__':main()





