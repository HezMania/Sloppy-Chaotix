"""Native MM-only detach preserves every actor field and unrelated standing owners."""
import hashlib,itertools,json,os,random,subprocess,sys,traceback
from pathlib import Path
import test_mm_32x as t
ROOT=t.ROOT;P=0xd000;Q=0xd4a0

def scenario(region='auto'):
 path=t.ROM.resolve();image=path.read_bytes();c=t.core(region,1,0,2)
 for a in range(P,0xf500,74):t.blank(c,a);t.long(c,a,t.address('TTZ_Return'))
 c.byte(0xf744,1);c.run(3)
 asm=f""" org $FFA400
 movem.l d0-d7/a0-a6,-(sp)
 move.l #${t.address('TTZ_Return'):X},(a0)
 movea.w ($FFFFA3F0).w,a0
 jsr (${t.address('MM_ReleaseTripStanding'):X}).l
 addq.w #1,($FFFFA3F2).w
 movem.l (sp)+,d0-d7/a0-a6
 rts
"""
 stem=ROOT/f'TEMPfolder/mm-trip-owner-oracle-{region}';stem.with_suffix('.asm').write_text(asm)
 p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
 for i,value in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa400+i,value)
 rng=random.Random(0x23444);count=0;released=preserved=0
 for slot,ps,qs,owners in itertools.product((32,42,80,127),(0,2,8,10,255),(0,2,8,10,255),((True,True),(True,False),(False,True),(False,False))):
  owner=P+slot*74;c.byte(owner+0x25,slot);c.word(0xa3f0,owner)
  expected=[]
  for a,status,same in zip((P,Q),(ps,qs),owners):
   for off in range(4,74):c.byte(a+off,rng.randrange(256))
   t.long(c,a,t.address('TTZ_Return'));c.byte(a+5,2);c.byte(a+0x2a,status);c.byte(a+0x41,slot if same else(slot+17)%128)
   state=bytearray(c.byte(a+off)for off in range(74))
   if same and status&8:state[0x2a]=(status&~8)|2;state[0x41]=0;released+=1
   else:preserved+=1
   expected.append(bytes(state))
  token=c.word(0xa3f2);t.long(c,P,0xffa400)
  for _ in range(4):
   c.run(1)
   if c.word(0xa3f2)!=token:break
  assert c.word(0xa3f2)==(token+1)&65535,('Release oracle did not run once',slot,ps,qs,owners)
  for a,expect in zip((P,Q),expected):
   actual=bytes(c.byte(a+off)for off in range(74));assert actual==expect,('Standing ownership/state changed',slot,ps,qs,owners,hex(a),[(i,x,y)for i,(x,y)in enumerate(zip(actual,expect))if x!=y])
  count+=1
 assert path.read_bytes()==image
 report=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),native_cases=count,matching_standing_actors_released=released,nonstanding_or_new_owner_actors_untouched=preserved,all74_actor_bytes_exact=True,both_actor_slots=True)
 (ROOT/f'32x/generated/test-mm-trip-release-ownership-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT '+json.dumps(report),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
