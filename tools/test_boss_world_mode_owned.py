"""Actual CPU/VDP proof that World mode waits in an owned MD record."""
import ctypes as C,hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_spring2 as f
from test_boss_md_capture import chunks
from boss_md_abi import md_stream_offset
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c;c.byte(0xff8d,6)
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def hardware():
  assert c.dll.retro_serialize(buf,size)
  state=chunks(bytes(buf.raw));return {k:state[k]for k in(3,5,6,8)}
 def call(label,a0=0x3c00,d0=0):
  regs=[0x11330000+i*0x10101 for i in range(15)];regs[0]=d0;regs[8]=0xffff0000|a0;regs[13]=f.address(label)
  for i,v in enumerate(regs):n.long(0xa400+i*4,v)
  token=(c.word(0xa3d0)+1)&65535;c.word(0xa3d0,token)
  for _ in range(3):
   c.run(1)
   if c.word(0xa3d2)==token:break
  assert c.word(0xa3d2)==token,label
 rows=[]
 for start,queued in((0x8c81,(0x8c89,)),(0x8c89,(0x8c81,)),(0x8c81,(0x8c81,)),(0x8c89,(0x8c89,)),(0x8c81,(0x8c81,0x8c89))):
  c.word(0xf5aa,0);c.word(0x7b82,0);c.word(0x7d00,0);c.word(0x7d1e,0)
  call('CBMD_WorldMode',d0=start);initial=hardware()
  for value in queued:call('CBMD_WorldMode',d0=value)
  expected=hardware()
  call('CBMD_WorldMode',d0=start);c.word(0xf5aa,0x4250);c.word(0x7b82,2)
  for value in queued:call('CBMD_WorldMode',d0=value)
  assert hardware()==initial,('Owned producer changed physical VDP early',start,queued)
  assert c.word(0x7d1c)==queued[-1] and c.word(0x7d1e)==0x574d
  stream=md_stream_offset()
  prefix=bytes((i*73+5)&255 for i in range(stream-64))
  for i,value in enumerate(prefix):c.byte(0x3c40+i,value)
  call('BP_MD_Begin');call('BP_MD_End')
  assert c.word(0x3c0c)==stream+8 and c.word(0x7d1e)==0
  assert bytes(c.byte(0x3c00+stream+i)for i in range(8))==struct.pack('>HHI',65535,0,queued[-1])
  call('BP_MD_Replay');actual=hardware()
  for k in(3,5,6):assert actual[k]==expected[k],('Physical memory changed',k)
  assert actual[8][:32]==expected[8][:32],('Final physical VDP registers',start,queued,actual[8][:32].hex(),expected[8][:32].hex())
  assert bytes(c.byte(0x3c40+i)for i in range(stream-64))==prefix,'MD capture/replay overwrote sealed GPU inputs'
  # The front frame's historical latch must not overwrite a newer producer's
  # software state. Hardware replay still uses the old frame's owned records.
  c.word(0x3c14,0xbeef);c.word(0xf640,0xdead)
  call('BP_MD_Replay');overlapped=hardware()
  assert c.word(0xf640)==0xdead,'Old replay overwrote the newer producer software latch'
  for k in(3,5,6):assert overlapped[k]==expected[k],('Overlapped replay physical memory changed',k)
  assert overlapped[8][:32]==expected[8][:32],'Overlapped replay changed the expected old-frame VDP registers'
  assert bytes(c.byte(0x3c40+i)for i in range(stream-64))==prefix,'Overlapped replay changed sealed GPU inputs'
  rows.append(dict(start=start,queued=list(queued),no_early_physical_write=True,owned_register_exact=True,physical_commit_matches_direct=True,newer_producer_latch_preserved=True,sealed_GPU_prefix_untouched=True))
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),cases=rows,controlled_CPU_correctness_only=True,performance_verified=False)
 (R/'32x/generated/test-boss-world-mode-owned.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
