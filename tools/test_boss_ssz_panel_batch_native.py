"""Rejected482F adjacent SSZ batching oracle; pin archived482F ROM/listing.

Production batching was removed after matched strict timing found no gain.
"""
import hashlib,itertools,json,os,random,struct,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c;rng=random.Random(8203)
 stem=R/f'TEMPfolder/panel-native-{os.getpid()}'
 stem.with_suffix('.asm').write_text(f''' org $FFFFA700
 move.w ($FFFFA3DC).w,($FFFFF590).w
 movea.l #$FFFFD908,a6
 jsr (${f.address('CB_QueueSSZPanel'):X}).l
 rts
''')
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert p.returncode==0,p.stdout+p.stderr
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa700+i,b)
 lookup=f.address;f.address=lambda name:0xffffa700 if name=='PanelStub'else lookup(name)
 poses=lookup('v_mars_objectposes')&65535;pairs=lookup('v_mars_objectpairs')&65535;dirty=lookup('v_mars_objectdirty')&65535
 c.byte(0xff8d,3)
 def read(a,z):return bytes(c.byte(a+i)for i in range(z))
 def write(a,b):
  for i,v in enumerate(b):c.byte(a+i,v)
 tests=[]
 for depth,i,j in itertools.product(range(8),range(12),range(12)):
  tests.append((2,(0x100,0x110,0xc440+3*j+(depth<<11)),0x100,0x110,6*i,depth<<11,'single'))
 for count in range(130):
  for typ in('single','batch','barrier'):
   tag=0xc440 if typ=='single' else 0xc462 if typ=='batch' else 0xc021
   prev=(0x100,0x110,tag)if typ!='batch'else(0x801,0,tag)
   tests.append((count,prev,0x100,0x110,66,0,typ))
 barriers=[(0x100,0x110,t)for t in(0xc441,0xc442,0xc463,0xc440|0x800,0xc021,0xc201,0xc480,0,65535)]
 barriers += [(0x101,0x110,0xc440),(0x100,0x111,0xc440),(0,0,0xc462),(0x1000,0,0xc462),(1,1,0xc462),(0xffff,0,0xc462)]
 for prev,x,y,off in itertools.product(barriers,(0x100,0x101),(0x110,0x111),(0,1,2,65,66,68,65535)):
  tests.append((17,prev,x,y,off,0,'barrier'))
 merges=appends=rejections=0
 for count,prev,x,y,off,depth,kind in tests:
  data=bytearray(rng.randbytes(768));before_guard=rng.randbytes(8);after_guard=rng.randbytes(8)
  index=min(max(count-1,0),127)
  if count:data[index*6:index*6+6]=struct.pack('>3H',*prev)
  mask=bytearray(rng.randbytes(8));expected=bytearray(data);outcount=count;wantdirty=0x1234
  if kind=='batch' and count<=128 and count:mask[index//16]|=1<<((index//2)&7)
  wantmask=bytearray(mask);merged=False
  if 1<=count<=128 and(x,y)==(0x100,0x110)and 0<=off<=66 and off%6==0:
   px,py,tag=prev;plain=tag^depth
   if plain==0xc462 and py==0 and 0<px<=0xfff:
    struct.pack_into('>H',expected,index*6,px|(1<<(off//6)));merged=True
   elif 0xc440<=plain<=0xc461 and(plain-0xc440)%3==0 and(px,py)==(0x100,0x110):
    bits=(1<<((plain-0xc440)//3))|(1<<(off//6));expected[index*6:index*6+6]=struct.pack('>3H',bits,0,0xc462|depth);merged=True
    wantmask[index//16]|=1<<((index//2)&7);wantdirty=1
  if merged:merges+=1
  elif count<128:
   new=struct.pack('>3H',x,y,((0xc440+(off>>1))|depth)&65535);old=expected[count*6:count*6+6];expected[count*6:count*6+6]=new;outcount+=1;appends+=1
   if old!=new:wantmask[count//16]|=1<<((count//2)&7);wantdirty=1
  else:rejections+=1
  write(poses-8,before_guard);write(poses,data);write(poses+768,after_guard);write(pairs,mask);c.word(dirty,0x1234)
  c.word(0xd910,x);c.word(0xd914,y);c.word(0xd92e,off);c.word(0xa3dc,count)
  # Input D3 is depth. Other caller-preserved registers carry explicitcanaries.
  regs=n.call('PanelStub',d2=0x19283746,d3=depth,a2=0xd800)
  assert c.word(0xf590)==outcount,('count',count,prev,x,y,off,depth)
  assert read(poses,768)==expected,('all768bytes',count,prev,x,y,off,depth)
  assert read(pairs,8)==wantmask and c.word(dirty)==wantdirty,('dirtymask',count,prev,x,y,off,depth)
  assert read(poses-8,8)==before_guard and read(poses+768,8)==after_guard,'recordboundscanary'
  for r in(3,6,7,8,9,11,12,13):assert regs[r]==n.last_regs[r],('callerGPR',r,count,prev)
 # Execute actual consecutive source submissions, not only prepared priorrecords.
 sequential=0
 for depth,order in itertools.product(range(8),(tuple(range(12)),tuple(reversed(range(12))),tuple(range(0,12,2))+tuple(range(1,12,2)))):
  write(poses,bytes(768));write(pairs,bytes(8));c.word(dirty,0);count=0
  for i in order:
   c.word(0xd910,0x100);c.word(0xd914,0x110);c.word(0xd92e,i*6);c.word(0xa3dc,count)
   n.call('PanelStub',d3=depth<<11);count=c.word(0xf590)
  assert count==1 and read(poses,6)==struct.pack('>3H',0xfff,0,0xc462|(depth<<11)),'Whole12-actor run'
  assert read(pairs,8)==bytes([1])+bytes(7) and c.word(dirty)==1,'Conversion dirty ownership'
  sequential+=1
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),actual_CPU_cases=len(tests)+sequential*12,independent_cases=len(tests),actual12_actor_sequences=sequential,merges=merges,fallback_appends=appends,capacity_rejections=rejections,all768payload_bytes=True,all128recordbounds_plus_invalid129=True,all12by12indices_all8depths=True,dirty_pair_masks_and_canaries=True,arbitrary_origins_malformed_intervening_records_barriers=True,caller_preserved_GPRs=True,packet_compaction_intentionally_changes_count_and_scratch_GPRs=True,performance_not_established=True)
 (R/'32x/generated/test-boss-ssz-panel-batch-native.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
