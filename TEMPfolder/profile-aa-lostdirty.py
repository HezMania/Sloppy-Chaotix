import sys,os,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
text=Path('32x/objects68k.asm').read_text();code=text[text.index('Mars_QueueLostRing:'):text.index('Mars_QueueRing:')]
a=code.index('        moveq #0,d1\n');b=code.index('@done:\n',a)
code=code[:a]+'''        move.w obX(a0),d0
        swap d0
        move.w obY(a0),d0
        move.l d0,(a1)+
        move.w #$1801,(a1)
        jmp ($%X).l
'''%t.address('Mars_MarkQueuedPair')+code[b:]
constants=' org $7FF00\nobX:equ $10\nobY:equ $14\nobRender:equ 4\n'+''.join(n+': equ $'+format(t.address(n),'X')+'\n' for n in('v_screenposx','v_screenposy','v_mars_objectcount','v_mars_objectposes'))
Path('TEMPfolder/lostqueue-fast.asm').write_text(constants+code)
r=subprocess.run(['./asm68k.exe','/p','/o','ae-','TEMPfolder/lostqueue-fast.asm,TEMPfolder/lostqueue-fast.bin'],capture_output=True);assert not r.returncode,r.stdout
b=Path('TEMPfolder/lostqueue-fast.bin').read_bytes();assert len(b)<=256,len(b)
rom=bytearray(t.ROM.read_bytes());assert rom[0x7ff00:0x80000]==bytes([255])*256
rom[0x7ff00:0x7ff00+len(b)]=b;struct.pack_into('>HI',rom,t.address('Mars_QueueLostRing'),0x4ef9,0x7ff00)
struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
p=Path('TEMPfolder/aa-lostdirty-candidate.32x');p.write_bytes(rom);t.ROM=p
for act in(0,4):
 try:r=t.busy('auto',act,1,True)
 except AssertionError as e:r=e.args[0]
 print(r,flush=True)
os._exit(0)
