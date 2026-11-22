"""Read-only native bottleneck diagnostic; substitutions never ship."""
import os,sys,json,traceback,struct,subprocess
from pathlib import Path
import test_aa_32x as t
kind=sys.argv[1];act=int(sys.argv[2]) if len(sys.argv)>2 else 1;time=int(sys.argv[3]) if len(sys.argv)>3 else 2
raw=bytearray(t.ROM.read_bytes())
def patch(label,code):
 at=t.address(label);raw[at:at+len(code)]=code
if kind=='aa':
 for label in ('AA_Button','AA_Obj00C','AA_Obj004','AA_WheelMesh','AA_Obj008','AA_Obj178','AA_Obj044','AA_Obj140','AA_BridgePiece','AA_Obj050','AA_ObstacleFront','AA_Obj034','AA_Catapult','AA_CatapultShaft','AA_Obj01C','AA_Obj174','AA_Obj2F0','AA_Obj2F4','AA_Obj280','AA_Obj284','AA_Obj290','AA_Obj28C','AA_ArmTip','AASpring'):patch(label,b'\x4e\x75')
elif kind=='solids':
 for label in ('AA_Solid','AA_Standing','AA_Touch'):patch(label,bytes.fromhex('023c00fe4e75'))
elif kind=='enemies':
 for label in ('AA_Obj280','AA_Obj284','AA_Obj290','AA_Obj28C','AA_ArmTip'):patch(label,bytes.fromhex('4e75'))
elif kind=='buttons':
 for label in ('AA_Button','AA_Obj00C','AA_Obj004','AA_WheelMesh'):patch(label,bytes.fromhex('4e75'))
elif kind.startswith('one-'):patch(kind[4:],bytes.fromhex('4e75'))
elif kind=='regularfast':
 start=t.address('Mars_QueueLostRing');end=t.address('Mars_QueueRing');leaf=bytes(raw[start:end]);assert leaf.count(bytes.fromhex('1801'))==3
 leaf=leaf.replace(bytes.fromhex('1801'),bytes.fromhex('1001'))
 # Keep the real non-level fallback and all exact lost-leaf dirty semantics.
 wrapper=bytes.fromhex('0c38000cf6006706')+struct.pack('>HI',0x4ef9,t.address('DisplaySprite'))
 raw[0x3f8000:0x3f8000+len(wrapper)+len(leaf)]=wrapper+leaf
 patch('Mars_QueueRing',struct.pack('>HI',0x4ef9,0x3f8000))
elif kind=='inventory':
 from collections import Counter,defaultdict
 import re
 names={int(m[1],16):m[2] for m in re.finditer(r'^([0-9A-F]{8})[^\n]*?\b([A-Za-z_][A-Za-z0-9_]*):',t.LIST.read_text(),re.M)}
 original=t.RenderState
 inventory={'time':time,'snapshots':[],'first64_callback_frames':Counter()}
 class Probe(original):
  def __init__(self,c):super().__init__(c);self.c=c;self.n=0
  def sample(self):
   c=self.c;counts=Counter()
   for a in range(0xd940,0xf500,74):
    ptr=c.word(a)<<16|c.word(a+2)
    if ptr:counts[names.get(ptr,hex(ptr))]+=1
   if self.n<=64:inventory['first64_callback_frames'].update(counts)
   if self.n in (0,1,2,8,16,32,64):inventory['snapshots'].append({'frame':self.n,'callbacks':dict(counts),'queue_count':c.word(0xf590)})
   self.n+=1
   return super().sample()
 t.RenderState=Probe
elif kind=='protected':
 start=t.address('AA_PointHurtActor');saved=raw[start:start+8]
 code=f""" org $3F8000
 tst.w $34(a1)
 bne.s protected
 tst.b ($FFFFFE2D).w
 bne.s protected
 dc.b {','.join('$'+format(b,'02X') for b in saved)}
 jmp (${start+8:X}).l
protected:
 moveq #-1,d0
 rts
"""
 asm=t.ROOT/'TEMPfolder/aa-protected-profile.asm';asm.write_text(code)
 proc=subprocess.run([str(t.ROOT/'asm68k.exe'),'/p','/o','ae-',f'{asm},{asm.with_suffix(".bin")}'],capture_output=True)
 assert b'0 error(s)' in proc.stdout,proc.stdout+proc.stderr
 body=asm.with_suffix('.bin').read_bytes();raw[0x3f8000:0x3f8000+len(body)]=body
 patch('AA_PointHurtActor',struct.pack('>HIH',0x4ef9,0x3f8000,0x4e71))
elif kind=='states':
 original=t.RenderState
 class Probe(original):
  def __init__(self,c):super().__init__(c);self.c=c;self.n=0
  def sample(self):
   if self.n in (0,1,10,30,60):
    c=self.c;rows=[]
    for a in range(0xd940,0xf500,74):
     ptr=c.word(a)<<16|c.word(a+2)
     if ptr==t.address('AA_Catapult'):rows.append([hex(a),c.word(a+16),c.word(a+20),c.byte(a+0x2a),c.byte(a+0x46),c.byte(a+0x3c),c.word(a+0x38)])
    print('STATE',self.n,rows,'actors',c.word(0xd010),c.word(0xd014),c.byte(0xd02a),c.byte(0xd041),c.word(0xd4b0),c.word(0xd4b4),c.byte(0xd4ca),c.byte(0xd4e1),flush=True)
   self.n+=1;return super().sample()
 t.RenderState=Probe
elif kind.startswith('cat-'):
 start=t.address('AA_Catapult');end=t.address('AA_CatapultLaunch')
 if kind=='cat-physics':
  at=raw.index(bytes.fromhex('0c280001003c'),start,end);raw[at:at+6]=struct.pack('>HI',0x4ef9,t.address('AA_Display'))
 elif kind=='cat-solid':
  target=t.address('AA_Solid')
  for at in range(start,end-3,2):
   if raw[at:at+2]==bytes.fromhex('6100') and at+2+int.from_bytes(raw[at+2:at+4],'big',signed=True)==target:raw[at:at+4]=bytes.fromhex('4e714e71')
 elif kind=='cat-standing':
  target=t.address('AA_Standing')
  for at in range(start,end-3,2):
   if raw[at:at+2]==bytes.fromhex('6100') and at+2+int.from_bytes(raw[at+2:at+4],'big',signed=True)==target:raw[at:at+4]=bytes.fromhex('023c00fe')
elif kind=='ycull':
 models=json.loads((t.ROOT/'32x/generated/aa-render-source.json').read_text())['models']
 code=f""" include \"Constants.asm\"
 include \"Variables.asm\"
 org $3F8000
 cmpi.l #${t.address('Map_AAObjects'):X},obMap(a0)
 bne.w draw
 moveq #0,d0
 move.b obFrame(a0),d0
 lsl.w #2,d0
 lea boxes(pc),a1
 move.w obY(a0),d1
 sub.w (v_screenposy).w,d1
 add.w (a1,d0.w),d1
 move.w 2(a1,d0.w),d0
 add.w d1,d0
 bmi.w done
 cmpi.w #224,d1
 bge.w done
draw:
 jsr (${t.address('DisplaySprite'):X}).l
done:
 jmp (${t.address('SSZ_Unload'):X}).l
boxes:
""".replace('\"','"')
 code+=''.join(f' dc.w {m[1]},{m[3]}\n' for m in models)
 asm=t.ROOT/'TEMPfolder/aa-ycull-profile.asm';asm.write_text(code)
 proc=subprocess.run([str(t.ROOT/'asm68k.exe'),'/p','/o','ae-',f'{asm},{asm.with_suffix(".bin")}'],capture_output=True)
 assert b'0 error(s)' in proc.stdout,proc.stdout+proc.stderr
 body=asm.with_suffix('.bin').read_bytes();raw[0x3f8000:0x3f8000+len(body)]=body
 patch('AA_Display',struct.pack('>HI',0x4ef9,0x3f8000))
elif kind=='solidfast':
 code=f""" include \"Constants.asm\"
 include \"Variables.asm\"
 org $3F8000
AA_FastSolid:
 tst.b obSolid(a0)
 bne.w full
 move.b obStatus(a0),d0
 andi.b #$28,d0
 bne.w full
 btst #0,(v_playermode+1).w
 beq.s primary
 move.b (v_tails+obStatus).w,d0
 andi.b #$28,d0
 beq.s primary
 move.w a0,d0
 subi.w #v_objspace&$FFFF,d0
 mulu.w #886,d0
 swap d0
 cmp.b (v_tails+$41).w,d0
 beq.w full
primary:
 lea (v_player).w,a1
 bsr.w near
 bcs.w full
 btst #0,(v_playermode+1).w
 beq.w done
 lea (v_tails).w,a1
 bsr.w near
 bcs.w full
done:
 rts
full:
 jmp (${t.address('SSZ_Solid'):X}).l
near:
 moveq #0,d0
 move.b obWidth(a0),d0
 addi.w #11,d0
 move.w obX(a1),d1
 sub.w obX(a0),d1
 add.w d0,d1
 add.w d0,d0
 cmp.w d0,d1
 bhi.s far
 moveq #0,d0
 move.b obHeight(a0),d0
 moveq #0,d1
 move.b obHeight(a1),d1
 add.w d1,d0
 addq.w #8,d0
 move.w obY(a1),d1
 sub.w obY(a0),d1
 add.w d0,d1
 add.w d0,d0
 cmp.w d0,d1
 bhi.s far
 ori #1,ccr
 rts
far:
 andi #$FE,ccr
 rts
""".replace('\"','"')
 asm=t.ROOT/'TEMPfolder/aa-solid-profile.asm';asm.write_text(code)
 proc=subprocess.run([str(t.ROOT/'asm68k.exe'),'/p','/o','ae-',f'{asm},{asm.with_suffix(".bin")}'],capture_output=True)
 assert b'0 error(s)' in proc.stdout,proc.stdout+proc.stderr
 body=asm.with_suffix('.bin').read_bytes();raw[0x3f8000:0x3f8000+len(body)]=body
 patch('AA_Solid',struct.pack('>HI',0x4ef9,0x3f8000))
elif kind=='floor':patch('ObjFloorDist',bytes.fromhex('72004e75'))
elif kind=='collision':patch('BuildCollisionCandidates',bytes.fromhex('4e75'))
elif kind=='queue':
 for label in ('Mars_QueueObject','Mars_QueueRing'):patch(label,bytes.fromhex('4e75'))
raw[0x18e:0x190]=struct.pack('>H',sum(struct.unpack('>'+str((len(raw)-512)//2)+'H',raw[512:]))&65535)
class R:
 def read_bytes(self):return bytes(raw)
t.ROM=R();t.OUT=t.ROOT/'TEMPfolder/aa-native-profile';t.OUT.mkdir(exist_ok=True)
try:r=t.busy('auto',act-1,1,act==1,time=time)
except AssertionError as e:r=e.args[0] if e.args else {"error":"entry"}
print('PROFILE '+json.dumps({'patch':kind,'result':r}),flush=True)
if kind=='inventory':
 inventory['first64_callback_frames']=dict(inventory['first64_callback_frames']);(t.OUT/f'inventory-act{act}-time{time}.json').write_text(json.dumps(inventory,indent=2)+'\n');print('INVENTORY '+json.dumps(inventory),flush=True)
os._exit(0)
