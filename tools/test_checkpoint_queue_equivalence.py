"""Native generic RememberState/Mars_QueueObject vs specialized checkpoint queue."""
import hashlib,itertools,json,os,random,struct,subprocess,sys,traceback
from pathlib import Path
import test_mm_32x as t
ROOT=t.ROOT;OBJ=0xd940

def main(region='auto'):
 image=t.ROM.read_bytes();path=t.ROM.resolve();asm=""" org $7F000
 move.w #$2700,sr
wait:
 move.w ($FFFFA3D0).w,d5
 cmp.w ($FFFFA3D2).w,d5
 beq.s wait
 move.w d5,($FFFFA3DA).w
 movea.w #$D940,a0
 move.w #53,d7
 movea.l ($FFFFA3DC).w,a5
 jsr (a5)
 move.w d7,($FFFFA3E0).w
 move.l a0,($FFFFA3E2).w
 move.w ($FFFFA3DA).w,($FFFFA3D2).w
 bra.s wait
"""
 stem=ROOT/f'TEMPfolder/checkpoint-queue-oracle-{region}';stem.with_suffix('.asm').write_text(asm);proc=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not proc.returncode,proc.stdout+proc.stderr
 payload=stem.with_suffix('.bin').read_bytes();assert set(image[0x7f000:0x7f400])=={255};patched=bytearray(image);patched[0x7f000:0x7f000+len(payload)]=payload;struct.pack_into('>H',patched,0x18e,sum(struct.unpack('>'+str((len(patched)-512)//2)+'H',patched[512:]))&65535);diag=stem.with_suffix('.32x');diag.write_bytes(patched);prior=t.ROM;t.ROM=diag;c=t.core(region,1);t.ROM=prior;t.long(c,0xd000,0x7f000);c.run(2)
 rng=random.Random(0x4373);states=[(4,n,0)for n in range(4)]+[(6,2,0),(6,2,4)];cases=[]
 for state,flip,priority,high in itertools.product(states,range(4),range(0,0x400,0x80),(False,True)):
  cases.append(dict(state=state,flip=flip,priority=priority,high=high,count=0,dirty=False,old='different',x=160,y=112))
 for x,y,count,dirty in itertools.product((-257,-129,-128,-33,-32,-31,-1,0,319,351,352,353,511,639,640,641,1000),(-129,-128,-127,0,351,352),(0,127,128),(False,True)):
  cases.append(dict(state=rng.choice(states),flip=rng.randrange(4),priority=rng.choice((0x200,0x280)),high=bool(rng.randrange(2)),count=count,dirty=dirty,old=rng.choice(('same','different','xy','model')),x=x,y=y))
 for state,flip,count,old in itertools.product(states,range(4),(0,1,126,127,128),('same','different','xy','model')):
  cases.append(dict(state=state,flip=flip,priority=0x280,high=False,count=count,dirty=bool(rng.randrange(2)),old=old,x=160,y=112))
 def run(target,case):
  for a in range(OBJ,OBJ+74):c.byte(a,0)
  t.long(c,OBJ,t.address('Lamppost'));t.long(c,OBJ+12,t.address('Map_Lamp'));c.byte(OBJ+4,0xc4|case['flip']);c.byte(OBJ+5,case['state'][0]);c.byte(OBJ+7,32);c.word(OBJ+8,case['priority']);c.word(OBJ+10,0x7a0|(0x8000 if case['high']else 0));c.byte(OBJ+0x22,case['state'][1]);c.word(OBJ+0x3a,case['state'][2]);c.byte(OBJ+0x47,10);c.word(OBJ+16,(1000+case['x'])&65535);c.word(OBJ+20,(1500+case['y'])&65535)
  for a in range(0xc800,0xcb20):c.byte(a,0xa5)
  for a in range(0xcfd0,0xcfd8):c.byte(a,0x55 if case['dirty']else 0)
  for a in range(0xfc00,0xfd40):c.byte(a,0xaa)
  c.word(0xf700,1000);c.word(0xf704,1500);c.word(0xf590,case['count']);c.word(0xf594,int(case['dirty']));c.word(0xf596,0xdead)
  if case['count']<128:
   at=0xc800+case['count']*6;model=17 if case['state'][0]==6 and not(case['state'][2]&4)else 13+case['state'][1];model|=(case['flip']<<8)|(case['priority']<<4)|(0x400 if case['high']else 0)
   c.word(at,(1000+case['x'])&65535 if case['old']in('same','model')else 0x5555);c.word(at+2,(1500+case['y'])&65535 if case['old']in('same','model')else 0x4444);c.word(at+4,model if case['old']in('same','xy')else 0x1111)
  t.long(c,0xa3dc,target);token=(c.word(0xa3d0)+1)&65535;c.word(0xa3d0,token)
  for _ in range(4):
   c.run(1)
   if c.word(0xa3d2)==token:break
  assert c.word(0xa3d2)==token,'Checkpoint native callback stalled'
  assert c.word(0xa3e0)==53 and c.word(0xa3e4)==OBJ,'Checkpoint A0/D7 caller contract changed'
  assert all(c.byte(a)==0xa5 for a in range(0xcb00,0xcb20)),'Checkpoint pose buffer overflow'
  return bytes(c.byte(a)for a in range(OBJ,OBJ+74))+bytes(c.byte(a)for a in range(0xc800,0xcb20))+bytes(c.byte(a)for a in range(0xcfd0,0xcfd8))+bytes(c.byte(a)for a in range(0xf590,0xf598))+bytes(c.byte(a)for a in range(0xfc00,0xfd40))
 hashes=[]
 for i,case in enumerate(cases):
  generic=run(t.address('RememberState'),case);special=run(t.address('Mars_RememberCheckpoint'),case);assert generic==special,('Checkpoint queue differs',i,case,[(j,a,b)for j,(a,b)in enumerate(zip(generic,special))if a!=b][:24]);hashes.append(hashlib.sha256(special).hexdigest())
  if i%300==0:print('Checked native checkpoint queues',i,flush=True)
 assert path.read_bytes()==image;report=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),native_cases=len(cases),all_four_frames_and_yellow_twirl=True,all_four_flips=True,all_eight_native_priorities=True,count_cases=[0,1,126,127,128],xy_model_same_changed_cases=True,dirty_pair_bytes_and_global_exact=True,viewport_edges_and_rememberstate_deletion_exact=True,full74_object_and258_respawn_plus62_canary_bytes_exact=True,all768_pose_bytes_exact=True,buffer_canaries=True,caller_a0_d7_preserved=True,case_hashes=hashes)
 (t.OUT/f'test-checkpoint-queue-equivalence-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT '+json.dumps({k:v for k,v in report.items()if k!='case_hashes'}),flush=True)
if __name__=='__main__':
 try:main(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

