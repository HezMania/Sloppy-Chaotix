"""Actual68000 source-boss traversal/high-water and candidate ABI proof."""
import ctypes as C,hashlib,itertools,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c
 def put(a,b):
  d=bytearray(b)
  if c.xor:d[::2],d[1::2]=b[1::2],b[::2]
  C.memmove(C.addressof(c.ram)+a,bytes(d),len(d))
 def get(a,z):
  b=bytes(c.ram[a:a+z])
  if not c.xor:return b
  d=bytearray(z);d[::2],d[1::2]=b[1::2],b[::2];return bytes(d)
 stem=R/f'TEMPfolder/bound-callback-{os.getpid()}'
 stem.with_suffix('.asm').write_text(f''' org $FFFFA700
 move.w sr,-(sp)
 movem.l d0-d1/a1,-(sp)
 moveq #127,d0
 sub.w d7,d0
 lsl.w #2,d0
 lea ($FFFFA800).w,a1
 adda.w d0,a1
 move.w 12(sp),(a1)
 movem.w d7,2(a1)
 cmpi.b #2,$2C(a0)
 bne.s Returned
 movea.l $38(a0),a1
 move.l #$FFFFA700,(a1)
 move.b #$80,4(a1)
 move.b #$47,$28(a1)
 move.w #160,$10(a1)
 move.w #100,$14(a1)
Returned:
 movem.l (sp)+,d0-d1/a1
 move.w (sp)+,ccr
 cmpi.b #1,$2C(a0)
 beq.w Deleted
 rts
Deleted:jmp (${f.address('DeleteObject'):X}).l
''')
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert p.returncode==0,p.stdout+p.stderr
 put(0xa700,stem.with_suffix('.bin').read_bytes()+bytes(len(stem.with_suffix('.bin').read_bytes())&1))
 def pool(slots,action=0,target=0):
  b=bytearray(128*74)
  for i in slots:
   a=i*74;struct.pack_into('>I',b,a,0xffffa700);b[a+4]=0x80;b[a+5]=2;b[a+0x28]=0x47;struct.pack_into('>HH',b,a+16,160,0);struct.pack_into('>H',b,a+20,100)
  b[5]=2
  if action:
   a=slots[0]*74;b[a+0x2c]=action;struct.pack_into('>I',b,a+0x38,0xffff0000+0xd000+target*74)
  return b
 scenarios=[((0,),0,0),((16,),0,0),((32,),0,0),((127,),0,0),((32,40,64),0,0),(tuple(range(32,128)),0,0),((80,),2,40),((32,),2,127),((127,),1,0),((32,95),1,0)]
 traversal=0
 for (slots,action,target),frozen,debug in itertools.product(scenarios,(False,True),(False,True)):
  initial=pool(slots,action,target);initial[5]=6 if frozen else 2;outputs=[]
  for label in('ExecuteObjectsLegacy','CB_ExecuteObjectsBounded'):
   put(0xd000,initial);put(0xa800,bytes(512));put(f.address('v_spritequeue')&65535,bytes(1024));c.word(0xa272,0);c.word(0xa274,0xffff);c.byte(0xff8d,3);c.byte(0xfe10,3);c.word(0xfe08,int(debug));c.byte(0xf600,12)
   regs=n.call(label);regs[13]=0;outputs.append((get(0xd000,128*74),get(0xa800,512),get(f.address('v_spritequeue')&65535,1024),regs,n.sr,c.word(0xa274)))
  assert outputs[0][:5]==outputs[1][:5],('Traversal/entryCCR/D7/GPR',slots,action,target,frozen,debug)
  expected=0xffff
  if not frozen and not debug:
   active=list(slots)
   if action==2 and target>slots[0]:active.append(target)
   expected=127-max(active)
  assert outputs[1][5]==expected,('Remaining bound',slots,action,target,frozen,debug,expected,outputs[1][5])
  traversal+=1
 candidates=0
 for count,enc,protected in itertools.product((0,1,2,16,32,64,95,96),range(2,8),(False,True)):
  b=pool(tuple(range(32,32+count)))
  for i in range(count):
   a=(32+i)*74;b[a+0x1e]=8;b[a+0x1f]=8;b[a+0x28]=0x47 if i%3 else 0x48
   struct.pack_into('>H',b,a+16,160+(i%4)*20)
  outputs=[]
  for label in('BuildCollisionCandidatesAA','BuildCollisionCandidatesSourceBoss'):
   put(0xd000,b);c.byte(0xd000+0x1e,19);c.byte(0xd4a0+0x1e,19);c.word(0xd010,160);c.word(0xd014,100);c.word(0xd4b0,168);c.word(0xd4b4,100);c.word(0xd034,127 if protected else 0);c.word(0xd4d4,127 if protected else 0)
   c.word(0xa274,96-count if count else 0xffff);c.byte(0xff8d,enc);c.word(0xfe08,0);c.word(f.address('f_restart')&65535,0);c.byte(0xf600,12)
   put(0xa000,bytes(512));regs=n.call(label);regs[13]=0;outputs.append((get(0xa000,512),regs,n.sr))
  assert outputs[0]==outputs[1],('Candidate exact lists/GPR/CCR',count,enc,protected)
  candidates+=1
 fallbacks=0
 for bound,reason in itertools.product((0,95,96,127,65535),('invalid','debug','dead','restart','scene','enc')):
  outputs=[]
  for label in('BuildCollisionCandidatesAA','BuildCollisionCandidatesSourceBoss'):
   put(0xd000,pool(tuple(range(32,128))));c.word(0xa274,bound);c.byte(0xff8d,8 if reason=='enc'else 3);c.word(0xfe08,int(reason=='debug'));c.byte(0xd005,6 if reason=='dead'else 2);c.word(f.address('f_restart')&65535,int(reason=='restart'));c.byte(0xf600,0 if reason=='scene'else 12);put(0xa000,bytes(512))
   if reason=='invalid' and bound<=95:continue
   regs=n.call(label);regs[13]=0;outputs.append((get(0xa000,512),regs,n.sr))
  if outputs:assert outputs[0]==outputs[1],('Full fallback',bound,reason);fallbacks+=bool(outputs)
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),traversal_cases=traversal,callback_CCR_D7_and_all_output_GPRs=True,earlier_later_children_self_deletion=True,all96_NPCs=True,candidate_ABI_cases=candidates,fallback_cases=fallbacks,exact_list_order_and_all_output_GPR_CCR=True,empty_slots_visibility_clear_contract=True,performance_not_established=True)
 (R/'32x/generated/test-boss-collision-bound.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
