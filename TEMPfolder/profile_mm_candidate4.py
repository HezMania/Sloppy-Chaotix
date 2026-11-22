from pathlib import Path
import re,struct,subprocess,os,sys,shutil
sys.path.insert(0,'tools');os.environ.update(MM_TEST_ROM=str(Path('TEMPfolder/mm-hud29.32x').resolve()),ENGINE_TEST_LISTING=str(Path('TEMPfolder/mm-hud29.lst').resolve()),ENGINE_TEST_SH2_LISTING=str(Path('TEMPfolder/mm-hud29-sh2.lst').resolve()))
import test_mm_32x as t
source=Path('_inc/MM Collision Candidates.asm').read_text();source=source[source.index('MM_BuildCollisionCandidates:'):source.index('MM_RefreshCandidateSizes:')];source=source[:source.index('        else\nMM_BuildCollisionCandidates:')]if '        else\nMM_BuildCollisionCandidates:'in source else source
start=source.index('@object:');end=source.index('        move.w a3,d0',start);body=source[start:source.index('@next:',start)];tail=source[end:]
# duplicate width literals with each body's local labels, use fourfold iteration counter, no caller consumes D6.
code=source[:start].replace('moveq #95,d6','moveq #23,d6')+'loop:\n'
for i in range(4):
 piece=re.sub(r'@(\w+)',lambda m:'@'+m[1]+'_'+str(i),body)
 code+=piece+'@next_'+str(i)+':\n        lea 74(a1),a1\n'
code+='        dbf d6,loop\n'+tail
# constants and external targets
asm=' org $7F000\n'
for token in sorted(set(re.findall(r'\b(?:v_\w+|MM_RefreshCandidateSizes|MM_RingCandidateWidth|Spikes|ob[A-Z]\w*)\b',code))):
 asm+=f'{token} equ ${t.address(token):X}\n'
code=code.replace('        if MM_RingCandidateWidth<=127\n','').replace('        else\n        move.w #MM_RingCandidateWidth,d4\n        endc\n','')
# Absolute subroutine required because external now far.
code=code.replace('bsr.w MM_RefreshCandidateSizes','jsr (MM_RefreshCandidateSizes).l')
asm+=code;stem=Path('TEMPfolder/mm-candidate4-29');stem.with_suffix('.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
b=bytearray(t.ROM.read_bytes());raw=stem.with_suffix('.bin').read_bytes();assert b[0x7f000:0x7f000+len(raw)]==b'\xff'*len(raw);b[0x7f000:0x7f000+len(raw)]=raw;struct.pack_into('>HI',b,t.address('MM_BuildCollisionCandidates'),0x4ef9,0x7f000)
# Also exact object executor unroll from prior probe, relocate its internal branch (PC relative) to7F800.
l=t.LIST.read_text();block=l[l.index('ExecuteObjects:'):l.index('; End of function ExecuteObjects')];at=int(re.search(r'^([0-9A-F]{8})[^\n]*@run:',block,re.M)[1],16);ex=Path('TEMPfolder/mm-execute4-28.bin').read_bytes();b[0x7f800:0x7f800+len(ex)]=ex;struct.pack_into('>HI',b,at,0x4ef9,0x7f800)
struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b);t.ROM=stem.with_suffix('.32x');t.OUT=Path('TEMPfolder/mm-candidate4-29-output');t.OUT.mkdir(exist_ok=True);shutil.copyfile('32x/generated/mm-render-source.json',t.OUT/'mm-render-source.json')
for m in(1,3):
 try:print('UNROLL',m,t.busy('auto',0,m,False,30,2),flush=True)
 except AssertionError as e:print('UNROLL',m,e,flush=True)
os._exit(0)


