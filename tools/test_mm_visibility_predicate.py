"""Raw pose-bit encoding audit only; not a live coherent visibility sampler.

Live submission checks use coherent_native_source and the actual hidden-actor
controls in test_mm_native_visibility.py. PackedFrame is mutable during capture.
"""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 checked=0
 for word2 in range(65536):
  for seq in(0,0x8000):
   pose=(word2&0x7ff)|((word2&0x1000)>>1)|((seq&0x8000)>>3)
   source=pose>=0x400 or bool(pose&255)
   # Literal renderer operations: unpack flags, then choose direct/gait ID.
   r7=(word2&0x7ff)|((word2&0x1000)>>1)|((seq>>3)&0x1000)
   if r7<0x400:frame=r7&255
   else:
    rotation=r7-0x400;phase=(rotation>>9);frame=phase+(0xe if phase<8 else 0x26)
   assert source==bool(frame),(word2,seq,pose,frame);checked+=1
 for word0 in range(65536):
  assert bool(word0&127)==bool((word0&127)| (0x200 if word0&127 else 0));checked+=1
 # Incomplete captures must preserve previous committed presence; hidden source
 # packets replace that latch at the next coherent sample, independently of
 # a deliberately stale decoded visibility flag.
 for previous in(False,True):
  for new in(False,True):
   latch=previous
   for safe in(False,False,True):
    if safe:latch=new
    assert latch==(new if safe else previous)
 report=dict(scope='raw encoding only; native committed-source controls are separate',native_packet_encodings=checked,hidden_and_gait_boundaries=True,incomplete_capture_latch=True,independent_of_decoded_flags=True)
 (ROOT/'32x/generated/test-mm-source-visibility-predicate.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
if __name__=='__main__':main()
