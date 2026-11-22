import sys,os,struct,types
from pathlib import Path
sys.path.insert(0,'tools');os.environ.update(AA_TEST_ROM='TEMPfolder/aa-engine3.32x',ENGINE_TEST_LISTING='TEMPfolder/aa-engine3.lst',ENGINE_TEST_SH2_LISTING='TEMPfolder/aa-engine3-sh2.lst')
import test_aa_32x as t
rom=bytearray(t.ROM.read_bytes());a=t.address('Players_SolidPartner');b=t.address('Dust_ReadDPLC');old=bytes.fromhex('02800000ffff80fc004a');new=bytes.fromhex('48c0c0fc037648404e71');count=0
p=a
while (p:=rom.find(old,p,b))>=0:rom[p:p+10]=new;count+=1;p+=10
assert count==3,count
struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
t.ROM=types.SimpleNamespace(read_bytes=lambda:bytes(rom))
for act in (0,4):
 try:r=t.busy('auto',act,1,True)
 except AssertionError as e:r=e.args[0]
 print('RECIPROCAL',act+1,r.get('gameplay_updates'),r.get('presented_frames'),r.get('longest_renderer_hold'),flush=True)
