"""Lossless MM runtime ID compilation and dense-editor fallback contract."""
import json,struct,tempfile
from pathlib import Path
from build_mm_chunk_runtime import prepare
ROOT=Path(__file__).resolve().parents[1]
def main():
 report=json.loads((ROOT/'levels/mm-runtime-chunks.json').read_text());checks=0
 for stem,info in report['variants'].items():
  old=(ROOT/f'map128/{stem} Full.bin').read_bytes();new=(ROOT/f'artunc/{stem} Runtime Chunk Source.bin').read_bytes();primary=(ROOT/f'collide/{stem} Primary.bin').read_bytes()
  for a,b in info['old_to_runtime'].items():
   a=int(a);chunk=old[a*128:(a+1)*128];assert new[b*128:(b+1)*128]==chunk
   colliding=any(w&0x1000 and primary[w&1023] for w, in struct.iter_unpack('>H',chunk))
   if report['classified']:assert (b>=128)==colliding,(stem,a,b)
   checks+=64
  source=(ROOT/f'levels/{stem.lower()}.bin').read_bytes();runtime=(ROOT/f'artunc/{stem} Runtime Layout.bin').read_bytes()
  assert source[:8]==runtime[:8]
  for side in (0,1):
   width=struct.unpack_from('>H',source,side*2)[0];height=struct.unpack_from('>H',source,4+side*2)[0]
   for y in range(height):
    a=struct.unpack_from('>H',source,8+y*4+side*2)[0]&4095;b=struct.unpack_from('>H',runtime,8+y*4+side*2)[0]&4095
    assert runtime[b:b+width]==bytes(info['old_to_runtime'][str(i)] for i in source[a:a+width])
 # Editing a stage beyond a128-ID class remains supported with ordinary IDs.
 with tempfile.TemporaryDirectory(dir=ROOT/'TEMPfolder',prefix='mm-chunk-fallback-') as folder:
  root=Path(folder)
  for p in ('map128','levels','collide','artunc','_inc'):(root/p).mkdir()
  layout=bytearray(4096);struct.pack_into('>4H',layout,0,200,1,1,1);struct.pack_into('>2H',layout,8,0x8208,0x82d0);layout[520:720]=bytes(range(200));layout[720]=0
  chunks=bytearray(32768)
  for i in range(1,200):struct.pack_into('>H',chunks,i*128,i)
  for n in range(1,6):
   for v in ('MD','SN'):
    stem=f'MM{n}-{v}';(root/f'map128/{stem} Full.bin').write_bytes(chunks);(root/f'levels/{stem.lower()}.bin').write_bytes(layout);(root/f'collide/{stem} Primary.bin').write_bytes(bytes(1024))
  cases=prepare(root);assert all(c['runtime_chunks']==bytes(chunks) and c['runtime_layout']==bytes(layout) for c in cases.values())
  assert 'equ 0' in (root/'_inc/MM Collision Flags.asm').read_text()
  # 201 runtime chunks reach $FF6400, so the optional height-offset RAM
  # must automatically fall back to the original shared-index reader.
  struct.pack_into('>4H',layout,0,201,1,1,1)
  struct.pack_into('>2H',layout,8,0x8208,0x82d1)
  layout[520:721]=bytes(range(201));layout[721]=0
  struct.pack_into('>H',chunks,200*128,200)
  for n in range(1,6):
   for v in ('MD','SN'):
    stem=f'MM{n}-{v}';(root/f'map128/{stem} Full.bin').write_bytes(chunks);(root/f'levels/{stem.lower()}.bin').write_bytes(layout)
  prepare(root)
  assert 'MM_RingHeightOffsetsCached: equ 0' in (root/'_inc/MM Collision Flags.asm').read_text()

 result=dict(source_blocks_preserved=checks,all_runtime_cells_remapped_losslessly=True,dense_edits_fall_back_to_ordinary_s3k_ids=True,classified=report['classified'])
 (ROOT/'32x/generated/test-mm-runtime-chunks.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
if __name__=='__main__':main()
