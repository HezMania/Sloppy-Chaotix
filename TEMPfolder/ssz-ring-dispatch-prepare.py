from pathlib import Path
import sys,struct
sys.path.insert(0,'tools')
from test_32x_sonic import address
s=Path('tools/test_ssz_32x.py').read_text().replace("ROOT=Path(__file__).resolve().parents[1]","ROOT=Path(r'F:\SonLVL\Dissasemblies\Sonic Engine')")
r=Path('sonic-engine.32x').read_bytes();start=r.index(struct.pack('>HI',0xc80,address('Map_SSZObjects')),address('Mars_ObjectModel'))
old=[]
for i in range(3):
 a=start+i*10;b=r[a:a+10];assert b[6:8]==bytes.fromhex('6700');old.append((b[:6],a+8+struct.unpack_from('>h',b,8)[0]))
new=bytearray()
for i,j in enumerate((2,0,1)):
 compare,target=old[j];a=start+i*10;new+=compare+bytes.fromhex('6700')+struct.pack('>h',target-a-8)
for i,j in enumerate((2,0,1)):
 assert new[i*10:i*10+6]==old[j][0]
 assert start+i*10+8+struct.unpack_from('>h',new,i*10+8)[0]==old[j][1]
print('Exactdispatch',hex(start),[hex(t) for _,t in old])
s=s.replace("em.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()",f"rom=bytearray((ROOT/'sonic-engine.32x').read_bytes());rom[{start}:{start+30}]=bytes.fromhex('{new.hex()}');struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-0x200)//2)+'H',rom[0x200:]))&65535);em.test_rom=lambda:bytes(rom)")
Path('TEMPfolder/ssz-ring-dispatch-proof.py').write_text("import sys;sys.path.insert(0,'tools')\n"+s)
