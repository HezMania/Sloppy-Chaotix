"""Actual68000 oldest native-MD producer and sent-descriptor invariants."""
import ctypes as C,hashlib,itertools,json,os,struct,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c;n.call('BPN_Initialize');epoch=c.word(0x7b84)
 states=(0,1,2,3,8,0xa,0x18,0x88,0x8008,0x108,0x10c,0x318)
 tickets=((1,2),(2,1),(65535,0),(0,65535),(7,15),(15,7),(0,0))
 selected=0
 for sa,sb,ea,eb,ts in itertools.product(states,states,(epoch,epoch+1),(epoch,epoch+1),tickets):
  for base,state,e,t in((0x3c00,sa,ea,ts[0]),(0x4e00,sb,eb,ts[1])):c.word(base,state);c.word(base+2,e);c.word(base+4,t)
  wanted=0
  for base,state,e,t in((0x3c00,sa,ea,ts[0]),(0x4e00,sb,eb,ts[1])):
   if state&8 and not state&(0x10|0x80|0x8000) and e==epoch:
    if not wanted or ((t-c.word(wanted+4))&65535)>=32768:wanted=base
  n.long(0x7b8e,0xdeadbeef);regs=n.call('BPN_SelectCaptureSlot')
  assert regs==n.last_regs,('Selector GPR',sa,sb,ea,eb,ts)
  assert n.readlong(0x7b8e)==(0xffff0000|wanted if wanted else 0),('Oldest producer',sa,sb,ea,eb,ts,wanted,hex(n.readlong(0x7b8e)))
  selected+=1
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def comm():
  assert c.dll.retro_serialize(buf,size);raw=buf.raw;q=12
  while q+5<len(raw):
   k,z=struct.unpack_from('<BI',raw,q);q+=5
   if k==32:return bytes(raw[q+0x20:q+0x30])
   q+=z
  raise AssertionError('32X registers absent')
 initial=comm();ack=struct.unpack_from('<H',initial,10)[0];assert ack&0xfff0 not in(0x7000,0x7200),('Receipt-free setup',hex(ack))
 n.long(0x7bdc,0);c.word(0x7bac,0);c.word(0x7bce,0);sent=0
 for base,state,count in itertools.product((0x3c00,0x4e00),(0x102,0x10a,0x11a),(0,1,2,127,128)):
  for i in range(64,1024):c.byte(base+i,(i*73+count)&255)
  c.word(base,state);c.word(base+2,epoch);c.word(base+4,23);c.word(base+0x20,count);n.long(0x7bf0,0xffff0000|base)
  prefix=bytes(c.byte(base+i)for i in range(1024));before=comm();captured=n.readlong(0x7bb0);published=c.word(0xf59e)
  regs=n.call('BPN_UploadSlot',a0=base)
  assert regs==n.last_regs,('Sent poll GPR',base,state,count)
  assert bytes(c.byte(base+i)for i in range(1024))==prefix,'Sent prefix mutated'
  assert comm()==before,'Polling resent a descriptor or transfer command'
  assert n.readlong(0x7bf0)==0xffff0000|base and n.readlong(0x7bb0)==captured and c.word(0xf59e)==published and not c.word(0x7bac),'Receipt-free polling changed ownership'
  sent+=1
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),oldest_selector_cases=selected,ticket_wrap_and_lowbit_alias=True,stale_epoch_failed_presented_MDready_excluded=True,selector_all_GPRs=True,sent_poll_cases=sent,sent_prefix_and_MMIO_unchanged=True,no_bind_or_resend=True,poll_all_GPRs=True,performance_not_established=True)
 (R/'32x/generated/test-boss-native-async-selector.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
