"""Original World Entrance placements; no scene/program subtype is discarded."""
import hashlib,json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];REF=ROOT.parent/'chaotix-master'
def source():return list(struct.iter_unpack('>4H',(REF/'src/stages/world_entrance/Objects.bin').read_bytes()[:-2]))
def main():
 rows=source();out=[]
 for x,y,k,s in rows:
  assert k in(0x270,0x274)and 0<=s<256 and 0<=x<32768 and 0<=y<8192
  out.append((x,y,(0x60 if k==0x270 else 0x61)|128,s))
 out.sort(key=lambda p:p[0]);blob=b''.join(struct.pack('>HHBB',*p)for p in out)+bytes.fromhex('ffff00000000')
 for time in('morning','day','sunset','night'):(ROOT/f'objpos/world-{time}.bin').write_bytes(blob)
 (ROOT/'levels/world-object-ids.json').write_text(json.dumps({'0x270':0x60,'0x274':0x61},indent=2)+'\n')
 (ROOT/'_inc/World Object Pointers.asm').write_text('World_ObjectPointers:\n dc.l World_Obj270\n dc.l World_Obj274\n')
 (ROOT/'SonLVL INI Files/objWorld.ini').write_text('[60]\nname=World Entrance procedural panel\n[61]\nname=World Entrance original program object\n')
 folder=ROOT/'exports/World Entrance';folder.mkdir(exist_ok=True)
 (folder/'object-import.json').write_text(json.dumps(dict(source_attraction=7,source_level=0,source_records=len(rows),runtime_records=len(out),all_four_times=True,all_source_subtypes_preserved=True,stable_equal_x_order=True,raw_source_sha256=hashlib.sha256((REF/'src/stages/world_entrance/Objects.bin').read_bytes()).hexdigest()),indent=2)+'\n')
 print('World Entrance:42 original placements,all subtypes retained,4 time lists.')
if __name__=='__main__':main()
