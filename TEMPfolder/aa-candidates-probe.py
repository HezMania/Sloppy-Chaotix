import os,sys,struct,subprocess
from pathlib import Path
os.environ['AA_TEST_ROM']='TEMPfolder/aa-engine4.32x';os.environ['ENGINE_TEST_LISTING']='TEMPfolder/aa-engine4.lst';os.environ['ENGINE_TEST_SH2_LISTING']='TEMPfolder/aa-engine4-sh2.lst'
sys.path.insert(0,'tools');import test_aa_32x as t
s=Path('TEMPfolder/aa-candidates-optimized.asm').read_text().replace('React_CollisionSizes',f'${t.address("React_CollisionSizes"):X}').replace('#Spikes',f'#${t.address("Spikes"):X}')
Path('TEMPfolder/aa-candidates-probe.asm').write_text(' include "Constants.asm"\n include "Variables.asm"\n org $3F8000\n'+s)
p=subprocess.run(['asm68k.exe','/p','/o','ae-','TEMPfolder/aa-candidates-probe.asm,TEMPfolder/aa-candidates-probe.bin'],capture_output=True);assert b'0 error(s)' in p.stdout,p.stdout+p.stderr
b=bytearray(t.ROM.read_bytes());code=Path('TEMPfolder/aa-candidates-probe.bin').read_bytes();assert b[0x3f8000:0x3f8000+len(code)]==b'\xff'*len(code);b[0x3f8000:0x3f8000+len(code)]=code
at=t.address('BuildCollisionCandidates');b[at:at+6]=struct.pack('>HI',0x4ef9,0x3f8000);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535)
Path('TEMPfolder/aa-candidates-probe.32x').write_bytes(b)
t.ROM=Path('TEMPfolder/aa-candidates-probe.32x')
try:print(t.busy('auto',0,1,True),flush=True)
except BaseException as e:print(e,flush=True)
os._exit(0)
