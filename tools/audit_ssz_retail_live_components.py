"""Read-only audit of the controlled intro on the unmodified retail ROM."""
from pathlib import Path
import struct,json,hashlib
from build_32x_sonic import nemesis
R=Path(__file__).resolve().parents[1]
def main():
 f=R/'TEMPfolder/retail-ssz-forced-intro';ram=(f/'frame-1200.ram').read_bytes();raw=(f/'frame-1200-vdp3.bin').read_bytes();vr=bytearray(raw);vr[::2]=raw[1::2];vr[1::2]=raw[::2];reg=(f/'frame-1200-vdp8.bin').read_bytes();rom=(R.parent/'chaotix-master/out/chaotix.32x').read_bytes();art=bytes(nemesis(rom[0x2d2388:]));sat=(reg[5]&127)*512
 w=lambda a:int.from_bytes(ram[a:a+2],'big')
 actual=[(struct.unpack_from('>H',vr,sat+i*8)[0]&1023,vr[sat+i*8+2],struct.unpack_from('>H',vr,sat+i*8+4)[0],struct.unpack_from('>H',vr,sat+i*8+6)[0]&511)for i in range(80)]
 rows=[]
 for ptr,mapping in ((0xb608,0x9d22da),(0xb7c8,0x9d22ce)):
  parts=[];p=mapping-0x700000
  while True:
   y,t,x=struct.unpack_from('>HHH',rom,p);p+=6;parts.append((y,t,x))
   if x&32768:break
  expected=[((y+w(ptr+12)-w(0xc1ee)+128)&1023,(y>>12)&15,(t+w(ptr+32))&65535,(x+w(ptr+8)-w(0xc1de)+128)&511)for y,t,x in parts]
  matches=[i for i in range(81-len(parts))if actual[i:i+len(parts)]==expected]
  assert len(matches)==1,(mapping,matches)
  rows.append(dict(actor=hex(ptr),source_class_state=hex(w(ptr+36)),mapping=hex(mapping),pieces=len(parts),source_attr=hex(w(ptr+32)),SAT_matching_start=matches[0]))
 bad=[i for i in range(176)if art[i*32:(i+1)*32]!=vr[(815+i)*32:(816+i)*32]]
 result=dict(passed=True,retail_rom_sha256=hashlib.sha256(rom).hexdigest(),reference='Original ROM, forced existing linked actor into original intro; no ROM changes; not natural navigation.',camera=[w(0xc1de),w(0xc1ee)],MD_components=rows,atlas_exact_tiles=176-len(bad),atlas_different_local_tiles=bad,atlas_variance_status='Unresolved runtime writer or forced-entry artifact; not imported into engine.',scope='Actual assembled original SAT versus original mapping records, with source camera/tile attributes. Not whole-frame equivalence or NTSC proof.')
 (R/'TEMPfolder/ssz-retail-live-md-components.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
if __name__=='__main__':main()
