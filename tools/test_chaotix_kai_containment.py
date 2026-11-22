"""Selected 68000 functional checks for Kai's native containment adapter.

Executes the implementation copied verbatim to test RAM against the candidate's
real player import/commit, sine, and landing routines. This is not an integrated
boss fight or NTSC timing measurement.
"""
import hashlib,json,math,os,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
ROOT=Path(__file__).resolve().parents[1]
PROXY,FIELD,WRAPPER=0xA280,0xA980,0xA680

def main():
 n=f.Native('auto',executor_address=0xA600);c=n.c
 source=(ROOT/'_inc/Chaotix Kai.asm').read_text();body=source[source.index('CB_KaiContain:'):source.index('CB_KaiFlash:')]
 globals=('CB_Sine','CB_CommitOne','CB_SyncOne','Sonic_ResetOnFloor','obAngle','obStatus','obVelX','obInertia')
 asm='\n'.join(f'{k}: equ ${f.address(k):X}' for k in globals)
 asm+=f'\n org $FFFF{WRAPPER:X}\nCB_KaiMathWrapper:\n lea ($FFFF{FIELD:X}).w,a6\n jmp CB_KaiContain\n'+body
 stem=ROOT/'TEMPfolder/kai-containment-native';stem.with_suffix('.asm').write_text(asm)
 result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
 assert not result.returncode,result.stdout+result.stderr
 program=stem.with_suffix('.bin').read_bytes();assert WRAPPER+len(program)<FIELD
 for i,b in enumerate(program):c.byte(WRAPPER+i,b)
 lookup=f.address;f.address=lambda name:0xFFFF0000|WRAPPER if name=='CB_KaiMathWrapper' else lookup(name)
 rows=[]
 for native in (f.P,f.Q):
  for name,x,y,vx,vy,angle,held,disabled in (
   ('floor',0x200,0x2F2,0x180,0x100,0,False,False),
   ('left',0x104,0x200,-0x100,0,0,False,False),
   ('right',0x2FC,0x200,0x100,0,0,False,False),
   ('ceiling',0x200,0x10E,0,-0x100,0,False,False),
   ('held',0x200,0x350,0,0,0,True,False),
   ('disabled',0x200,0x350,0,0,0,False,True),
  ):
   n.actor(native,x,y,vx,vy,airborne=True);n.long(f.P,0xFFFFA600)
   if native==f.Q:n.long(f.Q,lookup('TTZ_Return'))
   n.call('CB_SyncOne',a0=PROXY,a1=native)
   if held:c.byte(PROXY+7,0xE)
   if disabled:c.byte(PROXY+5,0x20)
   c.word(FIELD+8,0x200);c.word(FIELD+12,0x200);c.word(FIELD+0x36,angle)
   n.call('CB_KaiMathWrapper',a0=PROXY,a1=native)
   px,py=c.word(PROXY+8),c.word(PROXY+12)
   if name=='floor':assert py==0x2ED and c.byte(PROXY+0x25)&1 and n.readlong(PROXY+0x1C)==0
   elif name=='left':assert px==0x109 and n.readlong(PROXY+0x18)==0
   elif name=='right':assert px==0x2F7 and n.readlong(PROXY+0x18)==0
   elif name=='ceiling':assert py==0x113 and n.readlong(PROXY+0x1C)==0
   else:assert (px,py)==(x,y)
   rows.append(dict(actor=hex(native),case=name,x=px,y=py))
  for angle in (0x20,0x40,0x80):
   theta=angle*math.tau/256
   x=0x200+round(-math.sin(theta)*242);y=0x200+round(math.cos(theta)*242)
   n.actor(native,x,y,0,0x100,airborne=True);n.long(f.P,0xFFFFA600)
   if native==f.Q:n.long(f.Q,lookup('TTZ_Return'))
   n.call('CB_SyncOne',a0=PROXY,a1=native);c.word(FIELD+0x36,angle)
   n.call('CB_KaiMathWrapper',a0=PROXY,a1=native)
   px,py=c.word(PROXY+8),c.word(PROXY+12)
   localy=-math.sin(theta)*(px-0x200)+math.cos(theta)*(py-0x200)
   assert c.byte(PROXY+0x25)&1 and abs(localy-237)<=2,(angle,px,py,localy)
   rows.append(dict(actor=hex(native),case='rotated floor',angle=angle,local_y=localy))
 report=dict(rom_sha256=hashlib.sha256(n.image).hexdigest(),implementation_sha256=hashlib.sha256(body.encode()).hexdigest(),native_cases=rows,integrated_fight_or_timing_not_established=True)
 (ROOT/'32x/generated/chaotix-kai-containment.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except:traceback.print_exc();sys.stderr.flush();os._exit(1)
