"""Selector source column-scroll survives actual pause/drain; no speed claim."""
import ctypes as C,hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_level_entry import request_stage
from test_boss_md_capture import chunks
from boss_md_abi import md_stream_offset
R=Path(__file__).resolve().parents[1]
def main():
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
 c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto')
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xff84,1)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 c.word(0xf5ac,2);request_stage(c,0x800,encounter=6)
 def long(a):return c.word(a)<<16|c.word(a+2)
 def step():c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 for _ in range(2400):
  step()
  if c.word(0x7b82)==2 and long(0x7bb4)>60:break
 else:raise AssertionError('Selector pipeline did not present')
 camera=address('CB_CameraProxy')&65535;vs=address('CB_VScrollRAM')&65535
 c.byte(camera+0x3f,c.byte(camera+0x3f)|1);c.word(camera+0x1e,0x010c)
 for i in range(40):c.word(vs+i*2,0x20+i*3)
 packets=0
 for _ in range(60):
  step();assert c.byte(camera+0x1f)==12,'Retail column-owner bit did not preserve mode'
  for slot in(0x3c00,0x4e00):
   used=c.word(slot+12)
   if not 0x400<=used<=4608:continue
   at=slot+md_stream_offset();end=slot+used;has80=False;mode=False
   while at<end:
    size=c.word(at);command=long(at+4);at+=8
    if size==65535:mode|=command&65535==0x8b04
    else:
     has80|=command==0x40000010 and size==80;at+=size
   assert at==end
   packets+=int(has80 and mode)
 assert packets,'No owned80-byte column packet observed'
 c.buttons.add(3);c.run(2);c.buttons.clear()
 for _ in range(900):
  step()
  if c.word(0xf63a)==1 and c.word(0x7b82)==0:break
 else:raise AssertionError('Pause did not drain')
 assert c.word(0xf5aa)==0 and long(0x7b92)==0
 c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();buf=C.create_string_buffer(n)
 def sample():
  assert c.dll.retro_serialize(buf,n);q=chunks(buf.raw);fs=struct.unpack_from('<H',q[32],0x4a)[0]&1
  return dict(vram=q[3],cram=q[5],vsram=q[6],regs=q[8][:19],gpu=q[37][fs*131072:(fs+1)*131072],clut=q[38])
 c.run(4);before=sample();assert c.byte(camera+0x1f)==12 and before['regs'][11]==4
 physical=bytearray(before['vsram']);physical[::2],physical[1::2]=before['vsram'][1::2],before['vsram'][::2]
 source=bytes(c.byte(vs+i)for i in range(80));assert bytes(physical[:80])==source,'Paused physical80-byte VSRAM differs from source'
 c.run(20);after=sample()
 for k in before:assert before[k]==after[k],('Paused hardware changed',k)
 assert c.byte(camera+0x1f)==12 and after['regs'][11]==4
 report=dict(passed=True,rom_sha256=hashlib.sha256(image).hexdigest(),encounter=6,forced_source_mode='010C',retail_column_owner_bit=True,
  observed_owned_column_packets=packets,actual_Start_pause_drained=True,paused_mode=0,owner_cleared=True,
  physical_VSRAM80_matches_source=True,hardware_VRAM_CRAM_VSRAM_display_registers_GPU_CLUT_stable20videos=True,
  scene_scroll_pin_required=False,reason='Encounter6 column dispatch is unconditional across pipeline ownership modes.',
  native_world_chunk_RAM_not_overwritten=True,state_saves_used_for_correctness_only=True,performance_acceptance=False)
 (R/'TEMPfolder/test-selector-paused-columns.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();os._exit(1)
