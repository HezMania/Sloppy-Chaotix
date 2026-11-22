"""Edits to SonLVL Full assets must feed the runtime collision and tile rows."""
import json,shutil,struct,tempfile
from pathlib import Path
from build_aa_stage_config import ROOT,compile_foreground,compile_rows
from build_aa_full_background import rows_for

def main():
 stem='AA1-MD';paths=[f'map16/{stem} Full.bin',f'map128/{stem} Full.bin',f'levels/{stem.lower()}.bin']
 with tempfile.TemporaryDirectory(prefix='aa-editor-',dir=ROOT/'TEMPfolder') as folder:
  temp=Path(folder)
  for path in paths:
   (temp/path).parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/path,temp/path)
  blocks=bytearray((temp/paths[0]).read_bytes());chunks=bytearray((temp/paths[1]).read_bytes());layout=(temp/paths[2]).read_bytes()
  width,_,height,_=struct.unpack_from('>4H',layout)
  cells=[]
  for row in range(height):
   pointer=struct.unpack_from('>H',layout,8+row*4)[0]-0x8000;cells+=layout[pointer:pointer+width]
  chunk=next(c for c in cells if c)
  word=struct.unpack_from('>H',chunks,chunk*128)[0];block=word&1023
  # Edit an existing foreground block's actual tile words, and a chunk's flip /
  # solidity bits. These are the exact two files exposed by both SonLVL INIs.
  edited=(0x8011,0xa012,0xc013,0xe014);struct.pack_into('>4H',blocks,block*8,*edited)
  changed=word^0xcc00;struct.pack_into('>H',chunks,chunk*128,changed)
  (temp/paths[0]).write_bytes(blocks);(temp/paths[1]).write_bytes(chunks)
  count=compile_foreground(temp,stem)
  assert (temp/f'map128/{stem}.bin').read_bytes()==chunks
  assert (temp/f'map16/{stem}.bin').read_bytes()==blocks[:count*8]
  rows=compile_rows(blocks,chunks)
  expected=[]
  for y in range(2):
   for x in range(2):expected.append(edited[(1-y if changed&0x800 else y)*2+(1-x if changed&0x400 else x)]^((changed&0xc00)<<1))
  actual=[struct.unpack_from('>H',rows,chunk*512+(y*16+x)*2)[0] for y in range(2) for x in range(2)]
  assert actual==expected,(actual,expected)
  # A background-only Full block edit must reach the new complete-row DMA
  # bank, including both8-pixel strips and original chunk flip flags.
  bgpointer=struct.unpack_from('>H',layout,10)[0]&0xfff
  bgchunk=layout[bgpointer];bgword=struct.unpack_from('>H',chunks,bgchunk*128)[0]
  bgblock=bgword&1023;bgtiles=(0xe055,0xe056,0xe057,0xe058)
  struct.pack_into('>4H',blocks,bgblock*8,*bgtiles)
  (temp/paths[0]).write_bytes(blocks)
  fullrow=rows_for(temp,1)[0]
  expected_bg=[bgtiles[(1-y if bgword&0x800 else y)*2+(1-x if bgword&0x400 else x)]^((bgword&0xc00)<<1) for y in range(2) for x in range(2)]
  assert [struct.unpack_from('>H',fullrow,offset)[0] for offset in(0,2,128,130)]==expected_bg
  # IDs and collision index ownership stay unchanged; an unsupported RAM
  # reference must fail explicitly rather than silently using stale blocks.
  struct.pack_into('>H',chunks,chunk*128,(changed&0xfc00)|736);(temp/paths[1]).write_bytes(chunks)
  try:compile_foreground(temp,stem)
  except AssertionError as error:assert '736' in str(error),str(error)
  else:raise AssertionError('Foreground RAM capacity was not enforced')
  assert (temp/f'map16/{stem}.bin').read_bytes()==blocks[:count*8]
 report=dict(editor_full_block_edit_propagates=True,editor_full_chunk_edit_propagates=True,background_full_edit_reaches_complete_row_dma=True,independent_tile_row_check=True,preserved_ids=True,foreground_ram_limit=736,temp_fixture_removed=True)
 (ROOT/'32x/generated/test-aa-editor-roundtrip.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
if __name__=='__main__':main()
