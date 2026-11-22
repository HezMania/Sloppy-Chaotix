"""Check actual68000 entry decoding of allfive BBZ chunks after ROM compression."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_ring_loss import RenderState
R=Path(__file__).resolve().parents[1]
def scenario(region):
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image;c=em.Core(R/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);rows=[]
 for a in range(5):
  c.word(0xfe10,0x200+a);c.word(0xfe02,1);c.run(480)
  assert c.byte(0xf600)==12 and c.word(0xfe10)==0x200+a
  raw=(R/f'map128/BBZ{a+1 if a else ""}.bin').read_bytes();actual=bytes(c.byte(i)for i in range(32768));assert actual==raw,('Decoded chunk buffer differs',a)
  state=RenderState(c);native=c.word(0xfe04);first=prev=state.sample()[0];longest=held=0
  for _ in range(120):
   c.run(1);seq=state.sample()[0];held=held+1 if seq==prev else 0;longest=max(longest,held);prev=seq
  updates=(c.word(0xfe04)-native)&65535;assert updates>=119 and longest<=1
  rows.append(dict(act=a,decoded_bytes=len(raw),sha256=hashlib.sha256(actual).hexdigest(),gameplay_updates=updates,video_frames=120,longest_renderer_hold=longest,presented_frames=prev-first))
 result=dict(region=region,rom_sha256=hashlib.sha256(image).hexdigest(),actual_native_decoder=True,existing_chunk_bytes_unchanged=True,cases=rows)
 (R/f'32x/generated/test-bbz-transition-chunks-{region}.json').write_text(json.dumps(result,indent=2)+'\n');print('REPORT '+json.dumps(result),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
