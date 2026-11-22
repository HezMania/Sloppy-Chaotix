from pathlib import Path
import sys,struct
sys.path.insert(0,'tools')
from test_32x_sonic import address
s=Path('tools/test_ssz_32x.py').read_text().replace("ROOT=Path(__file__).resolve().parents[1]","ROOT=Path(r'F:\SonLVL\Dissasemblies\Sonic Engine')")
r=Path('sonic-engine.32x').read_bytes();start=address('Mars_SSZObjectModel')+6;done=start+50+struct.unpack_from('>h',r,start+50)[0]
assert done==start+50+struct.unpack_from('>h',r,start+50)[0]
rod=start+6+struct.unpack_from('>h',r,start+6)[0];base=0x7ff00;new=bytearray()
def emit(x):new.extend(bytes.fromhex(x))
def branch(op,target):a=base+len(new);new.extend(struct.pack('>HH',op,(target-a-2)&65535))
emit('700010020440001b0c40001c');branch(0x6200,base+48);emit('223c1800001b0101');branch(0x6700,base+48);emit('0c42001b');branch(0x6600,base+42);emit('4ef9');new.extend(struct.pack('>I',rod));emit('4ef9');new.extend(struct.pack('>I',start+8));emit('4ef9');new.extend(struct.pack('>I',done))
assert all((((f-27)&65535)<=28 and bool(0x1800001b&(1<<((f-27)&31))))==(f in(27,28,30,31,54,55)) for f in range(256))
# Replace only the first compare+branch; the trampoline reproduces these before
# rejoining the unchanged special-scale handlers. The production ROM stays intact.
patch=bytes.fromhex('4ef9')+struct.pack('>I',base)+bytes.fromhex('4e71')
s=s.replace("em.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()",f"rom=bytearray((ROOT/'sonic-engine.32x').read_bytes());rom[{start}:{start+8}]=bytes.fromhex('{patch.hex()}');rom[{base}:{base+len(new)}]=bytes.fromhex('{new.hex()}');struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-0x200)//2)+'H',rom[0x200:]))&65535);em.test_rom=lambda:bytes(rom)")
Path('TEMPfolder/ssz-model-filter-proof.py').write_text("import sys;sys.path.insert(0,'tools')\n"+s)
print('exact256frameselectors',hex(start),hex(done),hex(rod),len(new))
