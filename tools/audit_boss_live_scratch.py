"""Audit live boss chunk references before borrowing unused transition RAM."""
import json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def layout_ids(path):
 d=(ROOT/path).read_bytes();widths=struct.unpack_from('>2H',d);heights=struct.unpack_from('>2H',d,4);ids=set()
 for side,(width,height) in enumerate(zip(widths,heights)):
  for y in range(height):
   row=struct.unpack_from('>H',d,8+y*4+side*2)[0]&0xfff
   assert row+width<=len(d)
   ids.update(d[row:row+width])
 return dict(path=str(path),maximum_chunk=max(ids),borrowed_chunk_ids_referenced=sorted(ids&set(range(247,256))))
rows=[layout_ids(Path(p))for p in('levels/bbz5.bin','levels/world.bin','artunc/AA5-MD Runtime Layout.bin','artunc/AA5-SN Runtime Layout.bin','artunc/Chaotix Boss Arenas/SSZ Layout.bin','artunc/Chaotix Boss Arenas/CTTZ Layout.bin','artunc/Chaotix Boss Arenas/Kai Layout.bin')]
mm=json.loads((ROOT/'levels/mm-import.json').read_text())
for row in mm['levels']:
 if row['level']==5:
  assert row['chunks']<=247,('MM boss chunk bank overlaps live scratch',row)
  rows.append(dict(path=f'MM5-{row["variant"]} generated compact chunk bank',chunk_count=row['chunks'],borrowed_chunk_ids_referenced=[]))
source=[]
for tag in('Selector','Kai'):
 n=len((ROOT/f'artunc/Chaotix Boss Arenas/{tag} Source Chunks.bin').read_bytes());source.append(dict(tag=tag,start=0x6000,end_exclusive=0x6000+n));assert 0x6000+n<=0x7b80
assert all(not r['borrowed_chunk_ids_referenced']for r in rows)
# The frame queue additionally borrows chunk slots120..191. Check the entire
# live layouts, not just the older high-chunk transport scratch reservation.
for row in rows:
 assert row.get('maximum_chunk',row.get('chunk_count',0)-1)<120,('Live layout overlaps native frame slots',row)
remaps=[]
for tag in('Selector','Kai'):
 raw=(ROOT/f'artunc/Chaotix Boss Arenas/{tag} ChunkRemap.bin').read_bytes()
 ids=[value for value, in struct.iter_unpack('>h',raw)if value>=0]
 assert ids and max(ids)<120,(tag,'Dynamic source-block writer overlaps frame slots',max(ids))
 remaps.append(dict(tag=tag,nonnegative_targets=len(ids),maximum_target=max(ids),maximum_write_end=max(ids)*128+128))
report=dict(passed=True,live_only=True,ram_start='FF7B80',ram_end_exclusive='FF8000',native_chunk_ids=list(range(247,256)),layouts=rows,source_chunk_scratch=source,
 frame_slots=dict(start='FF3C00',end_exclusive='FF6000',bytes=9216,slots=2,stride=4608,first_borrowed_chunk=120,last_borrowed_chunk=191,dynamic_source_block_remaps=remaps),
 transition_clears_and_loads_overwrite_region=True,not_a_general_RAM_reservation=True)
(ROOT/'32x/generated/boss-live-scratch-audit.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
