"""Compare transition-compressed stage masks with their uncompressed builders.

Only a temporary output directory receives the raw reference build. The live
generated compressed archive and source definitions are read without mutation.
"""
import hashlib,json,re,struct
from pathlib import Path
import build_32x_stage_masks as masks
import signpost_art
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
def entries(path):
 return [tuple(map(int,row))for row in re.findall(r'dc.l \$02180000\+(\d+),(\d+),(\d+),(\d+)',path.read_text())]
def main():
 compressed=(OUT/'stage-mask-banks.bin').read_bytes();packed_entries=entries(OUT/'stage-mask-sources.asm')
 temp=ROOT/'TEMPfolder/stage-mask-raw-reference';temp.mkdir(exist_ok=True)
 original_encoder=signpost_art.encode_common;original_out=masks.OUT
 try:
  signpost_art.encode_common=bytes;masks.OUT=temp;masks.build_stage_masks()
 finally:
  signpost_art.encode_common=original_encoder;masks.OUT=original_out
 raw=(temp/'stage-mask-banks.bin').read_bytes();raw_entries=entries(temp/'stage-mask-sources.asm')
 assert len(packed_entries)==len(raw_entries)==9
 rows=[]
 for i,(packed,original)in enumerate(zip(packed_entries,raw_entries)):
  offset,words,cap,animation=packed;raw_offset,raw_words,raw_cap,raw_animation=original
  assert (words,cap,animation)==(raw_words,raw_cap,raw_animation)
  expected=raw[raw_offset:raw_offset+words*4]
  decoded=signpost_art.decode_common(compressed[offset:],words*4)
  assert decoded==expected,('Stage mask mismatch',i)
  width,height,definitions,patterns,cells=struct.unpack_from('>HHIII',decoded)
  assert cells==16 and 0<width<=256 and 0<height<=64
  assert 16<=definitions<len(decoded) and 16<=patterns<len(decoded)
  if cap:assert cap<len(decoded)
  if animation:assert animation<len(decoded)
  rows.append(dict(stage=i,codec=compressed[offset],decoded_bytes=len(decoded),sha256=hashlib.sha256(decoded).hexdigest(),cap_offset=cap,animation_offset=animation))
 proof=dict(passed=True,compressed_archive_bytes=len(compressed),raw_archive_bytes=len(raw),stages=rows,scope='All transition streams decode byte-exactly in the reference decoder. Live SH2 decode requires its own console fixture.')
 (OUT/'test-stage-mask-compression.json').write_text(json.dumps(proof,indent=2)+'\n');print(json.dumps(proof))
if __name__=='__main__':main()

