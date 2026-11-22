from pathlib import Path
import re,struct,subprocess,os,sys,json
sys.path.insert(0,'tools');os.environ.update(MM_TEST_ROM=str(Path('TEMPfolder/mm-sorted28.32x').resolve()),ENGINE_TEST_LISTING=str(Path('TEMPfolder/mm-sorted28.lst').resolve()),ENGINE_TEST_SH2_LISTING=str(Path('TEMPfolder/mm-sorted28-sh2.lst').resolve()))
import test_mm_32x as t
text=t.LIST.read_text();block=text[text.index('ExecuteObjects:'):text.index('; End of function ExecuteObjects')];at=int(re.search(r'^([0-9A-F]{8})[^\n]*@run:',block,re.M)[1],16)
asm=' org $7F000\nloop:\n'
for i in range(4):
 asm+=f' move.l (a0),d0\n beq.s next{i}\n movea.l d0,a1\n jsr (a1)\nnext{i}:\n lea 74(a0),a0\n'
 asm+=(' dbf d7,loop\n rts\n' if i==3 else ' subq.w #1,d7\n')
stem=Path('TEMPfolder/mm-execute4-28');stem.with_suffix('.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert p.returncode==0,p.stdout+p.stderr
b=bytearray(t.ROM.read_bytes());code=stem.with_suffix('.bin').read_bytes();assert b[0x7f000:0x7f000+len(code)]==b'\xff'*len(code);b[0x7f000:0x7f000+len(code)]=code;struct.pack_into('>HI',b,at,0x4ef9,0x7f000);struct.pack_into('>H',b,t.address('OscillateNumDo'),0x4e75);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b)
t.ROM=stem.with_suffix('.32x');t.OUT=Path('TEMPfolder/mm-execute4-28-output');t.OUT.mkdir(exist_ok=True);import shutil;shutil.copyfile('32x/generated/mm-render-source.json',t.OUT/'mm-render-source.json')
for m in(1,3):
 try:print('UNROLL',m,t.busy('auto',0,m,False,30,2),flush=True)
 except AssertionError as e:print('UNROLL',m,e,flush=True)
os._exit(0)
