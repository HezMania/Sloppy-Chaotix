import sys,os,re,struct,subprocess,json
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
base=t.ROM.read_bytes();src=Path('32x/aa-queue68k.asm').read_text();src=src.replace('        sub.w (v_screenposy).w,d0\n','        sub.w (v_screenposy).w,d0\n        move.w d0,d5\n',1)
src=src.replace('        move.b obFrame(a0),d2\n        bne.s @modelReady','''        move.b obFrame(a0),d2
        cmpi.b #40,d2
        blo.s @tightY
        cmpi.b #57,d2
        blo.s @depth
@tightY:
        addi.w #31,d5
        cmpi.w #287,d5
        bhs.w @done
@depth:
        tst.b d2
        bne.s @modelReady''',1)
refs=('v_mars_objectcount','v_screenposx','v_screenposy','v_mars_objectposes','v_mars_objectpairs','v_mars_objectdirty','Map_AAMesh')
const=' org $7FC00\n'+''.join(n+': equ $'+format(t.address(n),'X')+'\n' for n in refs)
const+=''.join(n+': equ $'+format(v,'X')+'\n' for n,v in{'obRender':4,'obActWid':7,'obX':16,'obY':20,'obMap':12,'obGfx':10,'obFrame':34,'obAngle':38,'obPriority':8}.items())
Path('TEMPfolder/aa-tight-y.asm').write_text(const+src)
r=subprocess.run(['./asm68k.exe','/p','/o','ae-','TEMPfolder/aa-tight-y.asm,TEMPfolder/aa-tight-y.bin'],capture_output=True);assert not r.returncode,r.stdout
code=Path('TEMPfolder/aa-tight-y.bin').read_bytes();rom=bytearray(base);assert len(code)<=1024 and rom[0x7fc00:0x80000]==bytes([255])*1024
rom[0x7fc00:0x7fc00+len(code)]=code
old=struct.pack('>HI',0x4ef9,t.address('Mars_QueueAAObject'));new=struct.pack('>HI',0x4ef9,0x7fc00);assert rom.count(old)==1,rom.count(old);rom=rom.replace(old,new)
struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
p=Path('TEMPfolder/aa13-tight-y.32x');p.write_bytes(rom);t.ROM=p
for act in(0,1):
 try:r=t.busy('auto',act,1,True)
 except AssertionError as e:r=e.args[0]
 print(r,flush=True)
os._exit(0)

