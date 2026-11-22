"""Actual hidden actor submissions invalidate the completed native-source latch."""
import sys,os,json,struct,hashlib,traceback
from pathlib import Path
import test_mm_32x as t
ROOT=t.ROOT

def main():
 c=t.core('auto',1,reset_transition_loader=True);c.byte(0xf744,1)
 for a in range(0xd940,0xf500,74):t.blank(c,a)
 actors=(0xd000,0xd4a0,t.address('v_tails_tail')&65535);display=t.address('DisplaySprite');idle=t.address('TTZ_Return')
 for n,a in enumerate(actors):
  t.long(c,a,display);c.byte(a+4,4);c.byte(a+0x22,1 if n<2 else 11);c.word(a+0x34,0);c.word(a+16,c.word(0xf700)+140+n*12);c.word(a+20,c.word(0xf704)+100)
 ranges=((t.address('Mars_Publish'),t.address('Mars_SendStage')),(t.address('Mars_ReadPose'),t.address('Mars_TailFrameIDs')))
 state=t.RenderState(c);rows=[];latch=False
 for label,callbacks,expected in [('both',(display,display,display),True),('hidden_sonic',(idle,display,display),False),('hidden_tails',(display,idle,idle),False),('both_restored',(display,display,display),True)]:
  for a,fn in zip(actors,callbacks):t.long(c,a,fn)
  c.run(32);safe=matching=0
  for _ in range(120):
   c.run(1);state.sample();value=t.coherent_native_source(state.buffer.raw,c.word(0xf586),ranges)
   if value is not None:latch=value;safe+=1
   matching+=latch==expected
  assert safe>=100 and matching==120,(label,safe,matching)
  rows.append(dict(case=label,safe_samples=safe,matching_committed_source_frames=matching,expected=expected))
 # Interrupt handlers cannot turn partially packed flags into committed state.
 raw=bytearray(100)
 for mask in(6,7):
  struct.pack_into('<I',raw,81,0);struct.pack_into('<I',raw,85,mask<<8);assert t.coherent_native_source(raw,6,ranges)is None
 for lo,hi in ranges:
  struct.pack_into('<I',raw,85,0x2300)
  for pc in(lo,hi-2):struct.pack_into('<I',raw,81,pc);assert t.coherent_native_source(raw,6,ranges)is None
 report=dict(rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),cases=rows,interrupts_and_partial_publication_rejected=True)
 (ROOT/'32x/generated/test-mm-native-source-visibility.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
if __name__=='__main__':
 try:main()
 except BaseException:traceback.print_exc();sys.stdout.flush();os._exit(1)
 sys.stdout.flush();os._exit(0)
