"""Actual disabled-frame exit and Drain ownership regression; correctness only."""
import ctypes as C,hashlib,json,os,re,struct,sys,traceback
from pathlib import Path
import test_spring2 as f
from test_cttz_cache_sh2 import chunks,swapped
R=Path(__file__).resolve().parents[1]
def main():
 fixed=os.environ.get('BOSS_DISABLED_DRAIN_FIXED')=='1';n=f.Native('auto',executor_address=0xa600);c=n.c;listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();lab=lambda k:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+k+':',listing,re.M)[1],16)&0x3ffff
 c.dll.retro_serialize_size.restype=C.c_size_t;length=c.dll.retro_serialize_size();buf=C.create_string_buffer(length)
 def save():assert c.dll.retro_serialize(buf,length);return bytes(buf.raw)
 def load(s):assert c.dll.retro_unserialize(C.create_string_buffer(bytes(s)),length)
 def ram(s):off,size=chunks(s)[36];return swapped(s[off:off+size])
 def values(s):return struct.unpack_from('>24I',ram(s),lab('BossPipeState'))
 def drain_call():
  try:return n.call('BPN_Drain')
  except AssertionError as error:
   assert error.args and error.args[0]==('Native routine stalled','BPN_Drain'),error
   # Production32767-poll timeout can exceed Native's generic3-frame mailbox
   # budget. Let that unchanged bounded routine return; do not alter its polls.
   for _ in range(12):
    c.run(1)
    if c.word(0xa3d2)==c.word(0xa3d0):return
   raise AssertionError('Production Drain did not return after bounded poll budget')
 for i,value in enumerate(bytes.fromhex('7000303900A1518A024000014E75')):c.byte(0xa740+i,value)
 lookup=f.address;f.address=lambda k:0xffffa740 if k=='ReadPhysicalFS'else lookup(k)
 def fs():return n.call('ReadPhysicalFS')[0]&1
 n.call('BPN_Initialize');n.call('BPN_Configure');assert c.word(0x7bae)==1 and not c.word(0x7bac)
 initial=save();parts=chunks(initial);sd,amount=parts[36];cpu,_=parts[26];state=bytearray(initial);r=ram(state);bp=lab('BossPipeState');pf=lab('PackedFrame');seq=struct.unpack_from('>H',r,pf+8)[0];assert not(seq&1)
 # A realConfigure precedes the forced captured disabled packet checkpoint.
 epoch=c.word(0x7b84);ticket=23
 for field,value in((20,0),(24,ticket),(28,1),(32,ticket),(36,epoch),(40,0),(44,0)):struct.pack_into('>I',r,bp+field,value)
 struct.pack_into('>HH',r,pf,0,0xa000);state[sd:sd+amount]=swapped(r);entry=0x06000000+lab('BossFrameCaptured');struct.pack_into('<I',state,cpu+56,seq);struct.pack_into('<I',state,cpu+64,entry);struct.pack_into('<I',state,cpu+68,entry);struct.pack_into('<I',state,cpu+76,0xf0);load(state)
 c.byte(0xff8d,5);c.byte(0xf600,12);c.word(0x7b82,2);c.word(0x7b80,2);c.word(0xf5aa,0x4250);c.run(8);disabled=save();v=values(disabled)
 assert v[0]==1 and v[7]==1 and v[10]==0 and v[11]==0,('Disabled path checkpoint',v)
 print('DISABLED_STATE',hex(struct.unpack_from('<I',disabled,chunks(disabled)[26][0]+64)[0]),hex(struct.unpack_from('>H',ram(disabled),pf)[0]),v,flush=True)
 # It reachedthe original legacyAcknowledge but retained Active beforeDrain.
 assert struct.unpack_from('>I',ram(disabled),lab('QueuedFrame'))[0]==seq
 for attempt in range(12):
  drain_call()
  if not c.word(0x7b82):break
 v=values(save())
 if fixed:assert not c.word(0x7b82) and not c.word(0xf5aa) and not c.word(0x7bac) and v[7]==0,('Drain did not complete',v,c.word(0x7bac))
 else:assert c.word(0x7b82)==2 and c.word(0xf5aa)==0x4250 and c.word(0x7bac)==0x6029 and v[7]==1,('Baseline did not reproduce',v)
 result=dict(real_disabled_layer_path=True,active_before=1,active_after=v[7],native_mode=c.word(0x7b82),native_fault=hex(c.word(0x7bac)),actual_drain_completed=fixed)
 negatives=[]
 if fixed:
  for ready,arm in((1,0),(2,0),(0,1),(1,1),(2,1)):
   state=bytearray(initial);parts=chunks(state);sd,amount=parts[36];cpu,_=parts[26];r=ram(state)
   for field,value in((20,0),(28,1),(32,ticket),(36,epoch),(40,ready),(44,arm)):struct.pack_into('>I',r,bp+field,value)
   state[sd:sd+amount]=swapped(r);entry=0x06000000+lab('ReadCommand');struct.pack_into('<I',state,cpu+64,entry);struct.pack_into('<I',state,cpu+68,entry);struct.pack_into('<I',state,cpu+76,0xf0);load(state);c.byte(0xff8d,5);c.byte(0xf600,12);c.word(0x7b82,2);c.word(0xf5aa,0x4250)
   before_fs=fs();before=save();palette_off,palette_size=chunks(before)[38];palette=before[palette_off:palette_off+palette_size]
   drain_call();c.run(2);after=save();v=values(after);po,ps=chunks(after)[38]
   assert v[7]==1 and v[10]==ready and v[11]==arm and c.word(0x7b82)==2 and c.word(0xf5aa)==0x4250 and c.word(0x7bac)==0x6029,('Protected owner cleared',ready,arm,v)
   assert fs()==before_fs,('Unowned FS request',ready,arm)
   assert palette==after[po:po+ps],('CLUT changed without completed ownership',ready,arm)
   negatives.append(dict(ready=ready,arm=arm,Active_preserved=True,no_Drain_ACK=True,CLUT_unchanged=True,physical_FS_unchanged=True))
 enable_negative=False
 if fixed:
  state=bytearray(initial);parts=chunks(state);sd,amount=parts[36];cpu,_=parts[26];r=ram(state)
  for field,value in((0,1),(20,0),(28,1),(32,ticket),(36,epoch),(40,0),(44,0)):struct.pack_into('>I',r,bp+field,value)
  state[sd:sd+amount]=swapped(r);entry=0x06000000+lab('ReadCommand');struct.pack_into('<I',state,cpu+64,entry);struct.pack_into('<I',state,cpu+68,entry);load(state);c.run(4);v=values(save());assert v[0]==1 and v[7]==1 and v[10]==0 and v[11]==0,('Enabled frame canceled',v);enable_negative=True
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),fixed_expected=fixed,Enable1_Active_preserved=enable_negative,actual_68000_SH2=True,disabled=result,protected_READY_ARM_cases=negatives,correctness_state_fixture=True,NTSC_not_tested=True)
 (R/f'32x/generated/test-boss-disabled-drain-{report["rom_sha256"][:8]}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
