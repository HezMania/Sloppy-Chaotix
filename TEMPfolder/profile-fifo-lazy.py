import sys,os,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
base=t.ROM.read_bytes();s=Path('32x/objects68k.asm').read_text();s=s[s.index('Mars_SendObjectBulk:'):s.index('Mars_ObjectExchange:')]
s=s.replace('        move.w #511,d1\n@room:\n','        tst.b -11(a1)\n        bpl.s @next\n        move.w #510,d1\n@room:\n',1)
s=s.replace('bsr.w Mars_ObjectExchange','jsr (Mars_ObjectExchange).l')
refs=('v_mars_objectposes','v_mars_objectfail','v_mars_objectprevious','Mars_ObjectExchange');h=' org $7FF00\n'+''.join(n+': equ $'+format(t.address(n),'X')+'\n' for n in refs)
Path('TEMPfolder/fifo-lazy.asm').write_text(h+s);r=subprocess.run(['./asm68k.exe','/p','/o','ae-','TEMPfolder/fifo-lazy.asm,TEMPfolder/fifo-lazy.bin'],capture_output=True);assert not r.returncode,r.stdout
code=Path('TEMPfolder/fifo-lazy.bin').read_bytes();rom=bytearray(base);assert len(code)<=256 and rom[0x7ff00:0x80000]==bytes([255])*256
rom[0x7ff00:0x7ff00+len(code)]=code;struct.pack_into('>HI',rom,t.address('Mars_SendObjectBulk'),0x4ef9,0x7ff00)
struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
p=Path('TEMPfolder/aa15-fifo-lazy.32x');p.write_bytes(rom);t.ROM=p
for act in(0,1):
 try:r=t.busy('auto',act,1,True)
 except AssertionError as e:r=e.args[0]
 print(r,flush=True)
os._exit(0)

