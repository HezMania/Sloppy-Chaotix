"""Compare actual SH2 bucket membership/order with the immutable32-bit baseline."""
import ctypes as C,hashlib,json,os,random,re,struct,subprocess
from pathlib import Path
import test_spring2 as f
from test_cttz_cache_sh2 import chunks,swapped
R=Path(__file__).resolve().parents[1]
BASE=R/'TEMPfolder/object-buckets-32bit-reference.json'

def main():
 capture=os.environ.get('BOSS_BUCKET_CAPTURE')=='1'
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 def lab(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
 sha=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest()
 if capture:assert sha=='5c4479ceec35a87fe25b4aeaf6f9e6150c6118591c4ae3bcff5943d861ffa505','Baseline must be original pointer-node implementation'
 n=f.Native('auto',executor_address=0xa600);c=n.c
 c.dll.retro_serialize_size.restype=C.c_size_t;length=c.dll.retro_serialize_size();buf=C.create_string_buffer(length);assert c.dll.retro_serialize(buf,length)
 initial=bytes(buf.raw);parts=chunks(initial);off,amount=parts[36];base=swapped(initial[off:off+amount])
 code=f''' org $0603F200
 mov.w #$F0,r0
 ldc r0,sr
 mov.l #$FFFFFE92,r0
 mov #$11,r1
 mov.b r1,@r0
 mov.l #${lab('BucketObjectFrame'):X},r0
 jsr @r0
 nop
 mov.l #$0603F6E0,r0
 mov #1,r1
 mov.l r1,@r0
Halt:bra Halt
 nop
 lits
'''
 stem=R/f'TEMPfolder/buckets-sh2-{os.getpid()}';stem.with_suffix('.asm').write_text(code)
 p=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(stem.with_suffix('.asm').relative_to(R))+','+str(stem.with_suffix('.bin').relative_to(R))+',,'+str(stem.with_suffix('.lst').relative_to(R))],cwd=R,capture_output=True);assert not p.returncode,p.stdout+p.stderr
 code=stem.with_suffix('.bin').read_bytes();text=stem.with_suffix('.lst').read_text();halt=int(re.search(r'^([0-9A-F]+)[^\n]*\bHalt:',text,re.M)[1],16)
 rng=random.Random(48159);inputs=[]
 for bank in (2,3,6,8,9,10,11,12,13,14,15):
  for count in (0,1,2,63,127,128):
   for _ in range(4):
    records=[(rng.randrange(65536),rng.randrange(65536),rng.randrange(65536))for i in range(count)]
    inputs.append((bank,records))
  # Exhaust every low-byte tag across all priority/overlay bits.
  for depth in range(16):
   for half in range(2):
    records=[(i,65535-i,0xc000|(depth<<9)|(half*128+i))for i in range(128)]
    inputs.append((bank,records))
 old=json.loads(BASE.read_text())if not capture else None
 results=[];heads=lab('ObjectBucketHeads')&0x3ffff;nodes=lab('ObjectBucketNodes')&0x3ffff;frame=lab('ObjectFrame')&0x3ffff
 for case,(bank,records) in enumerate(inputs):
  ram=bytearray(base);ram[0x3f200:0x3f200+len(code)]=code;ram[0x3f6e0:0x3f6e4]=bytes(4)
  struct.pack_into('>I',ram,lab('ObjectArtBank')&0x3ffff,bank);struct.pack_into('>I',ram,lab('ObjectFrameCount')&0x3ffff,len(records))
  data=b''.join(struct.pack('>3H',*v)for v in records);ram[frame:frame+768]=data.ljust(768,b'\xa5')
  extent=1024 if capture else 512;ram[nodes:nodes+extent]=b'\xc3'*extent
  state=bytearray(initial);state[off:off+amount]=swapped(ram)
  for kind,pc,sp in ((26,0x0603f200,0x0603ff00),(29,halt,0x0603fb00)):
   at,_=parts[kind];struct.pack_into('<I',state,at+60,sp);struct.pack_into('<I',state,at+64,pc);struct.pack_into('<I',state,at+68,pc);struct.pack_into('<I',state,at+76,0xf0)
  assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),len(state));c.run(1);assert c.dll.retro_serialize(buf,length)
  at,sz=chunks(buf.raw)[36];actual=swapped(buf.raw[at:at+sz]);assert struct.unpack_from('>I',actual,0x3f6e0)[0]==1
  membership=[];seen=set()
  for head in struct.unpack_from('>16I',actual,heads):
   order=[]
   while head:
    node=(head&0x3ffff)if capture else nodes+4*(head-1)
    assert nodes<=node<nodes+extent and node not in seen,(case,hex(node),head)
    seen.add(node)
    if capture:
     source,head=struct.unpack_from('>2I',actual,node);source=(source&0x3ffff)-frame
    else:source,head=struct.unpack_from('>2H',actual,node)
    assert source%6==0 and source//6<len(records),(case,source)
    order.append(source//6)
   membership.append(order)
  assert actual[frame:frame+768]==ram[frame:frame+768],('Immutable source',case)
  assert actual[nodes+len(seen)*(8 if capture else 4):nodes+extent]==b'\xc3'*(extent-len(seen)*(8 if capture else 4)),('Node allocation bounds',case)
  if old is not None:assert membership==old['membership'][case],('Bucket order changed',case,bank,membership,old['membership'][case])
  results.append(membership)
 report=dict(passed=True,capture=capture,rom_sha256=sha,cases=len(inputs),nodes128=True,heads16=True,metadata_priority_overlay_order_exact=True,source_immutable=True,unused_node_canaries=True,performance_not_established=True)
 if capture:BASE.write_text(json.dumps(dict(**report,membership=results)))
 else:(R/'32x/generated/test-object-buckets-sh2.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps(report))
if __name__=='__main__':main()
