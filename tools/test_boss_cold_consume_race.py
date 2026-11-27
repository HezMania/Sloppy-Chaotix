"""Deterministic actual68000/SH2 final legacy packet consume/cold race.

Correctness-only state fixture parks Master, schedules native consume after
publication, then resumes original capture/validation/shader/SwapBuffer code.
No ACK, obsolete-frame predicate, source gameplay, or timing threshold is faked.
"""
import ctypes as C,hashlib,itertools,json,os,re,struct,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
from test_cttz_cache_sh2 import chunks,swapped
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c;listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();lab=lambda k:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+k+':',listing,re.M)[1],16)
 capture=int(re.search(r'^([0-9A-F]+)[^\n]*mov\.l #CaptureObjects,r0',listing,re.M)[1],16)
 oldrom=(R/'TEMPfolder/bbz-partner-experimental-menu.32x').read_bytes();oldlist=(R/'TEMPfolder/bbz-partner-experimental-menu.lst').read_text();ol=lambda k:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+k+':',oldlist,re.M)[1],16)
 original=oldrom[ol('Mars_ConsumeFrame'):ol('Mars_VBlank')];assert 20<len(original)<128
 stem=R/f'TEMPfolder/cold-consume-race-{os.getpid()}'
 stem.with_suffix('.asm').write_text(' org $FFFFA780\n dc.b '+','.join('$%02X'%x for x in original)+'''\n org $FFFFA880
 move.w ($FFFFB900).l,($A15128).l
 move.w ($FFFFB900).l,($FFFFF58E).w
 rts
 org $FFFFA8A0
 lea ($A15120).l,a1
 lea ($FFFFB910).l,a0
 moveq #7,d0
ReadIO: move.w (a1)+,(a0)+
 dbf d0,ReadIO
 rts
''')
 q=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not q.returncode,q.stdout+q.stderr
 for i,v in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa780+i,v)
 lookup=f.address;f.address=lambda k:dict(OriginalConsume=0xffffa780,PublishTest=0xffffa880,ReadIO=0xffffa8a0).get(k,lookup(k)if k not in('OriginalConsume','PublishTest','ReadIO')else 0)
 park=stem.with_name(stem.name+'-sh2');park.with_suffix('.asm').write_text(''' org $0603F200
Park:
 mov.l #$20004028,r0
 mov.w @r0,r0
 mov.l #$2000402C,r0
 mov.w @r0,r0
 bra Park
 nop
 lits
''');q=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(park.with_suffix('.asm').relative_to(R))+','+str(park.with_suffix('.bin').relative_to(R))],capture_output=True);assert not q.returncode,q.stdout+q.stderr
 parkcode=park.with_suffix('.bin').read_bytes();c.dll.retro_serialize_size.restype=C.c_size_t;length=c.dll.retro_serialize_size();buf=C.create_string_buffer(length)
 def save():assert c.dll.retro_serialize(buf,length);return bytes(buf.raw)
 def load(state):assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),length)
 n.call('BPN_Initialize');initial=save();parts=chunks(initial);sd,amount=parts[36];cpu,_=parts[26];base=bytearray(initial);ram=swapped(base[sd:sd+amount]);ram[0x3f200:0x3f200+len(parkcode)]=parkcode;base[sd:sd+amount]=swapped(ram);struct.pack_into('<I',base,cpu+64,0x0603f200);struct.pack_into('<I',base,cpu+68,0x0603f200);struct.pack_into('<I',base,cpu+76,0xf0)
 reports=[]
 for guarded in(False,True):
  load(base);c.byte(0xff8d,2);c.byte(0xf600,12);c.word(0xfe08,0);c.word(0x7b80,2);c.word(0x7b82,0);c.word(0xf5aa,0);c.byte(0xf5af,0)
  n.call('ReadIO');oldack=c.word(0xb91a);oldseq=c.word(0xb918)&0xbffe;seq=(oldseq&~14)|((oldseq+2)&14);assert seq!=oldack
  c.word(0xb900,seq);n.call('PublishTest');n.call('Mars_ConsumeFrame'if guarded else'OriginalConsume');n.call('ReadIO');consumed=c.word(0xb918);assert consumed==(seq if guarded else seq|0x4000)
  # ColdPhase remains0 at consume: this is the earliest IRQ race window.
  assert c.byte(0xf5af)==0;c.byte(0xf5af,1)
  state=bytearray(save());parts=chunks(state);sd,amount=parts[36];cpu,_=parts[26];ram=swapped(state[sd:sd+amount]);struct.pack_into('>H',ram,(lab('PackedFrame')&0x3ffff)+8,seq);before=struct.unpack_from('>I',ram,lab('QueuedFrame')&0x3ffff)[0];state[sd:sd+amount]=swapped(ram);struct.pack_into('<I',state,cpu+56,seq);struct.pack_into('<I',state,cpu+64,capture);struct.pack_into('<I',state,cpu+68,capture);load(state);c.run(12)
  state=save();sd,amount=chunks(state)[36];ram=swapped(state[sd:sd+amount]);queued=struct.unpack_from('>I',ram,lab('QueuedFrame')&0x3ffff)[0];n.call('ReadIO');ack=c.word(0xb91a)
  if guarded:assert queued==seq and ack==seq,('Guarded frame did not actually queue/ACK',seq,queued,ack)
  else:assert queued==before and ack!=seq,('Original lost-frame control did not reproduce',seq,before,queued,ack)
  for attempt in range(12):
   n.call('BPN_ColdPrepare')
   if c.word(0xf5aa)==0x4250:break
  if guarded:assert c.word(0xf5aa)==0x4250 and c.word(0x7b82)==2 and not c.word(0x7bac),'Complete cold handoff failed'
  else:assert c.byte(0xf5af)==1 and c.word(0xf5aa)==0,'Negative control unexpectedly escaped lost ACK'
  reports.append(dict(guarded=guarded,seq=hex(seq),consume_COMM8=hex(consumed),queued_before=hex(before),queued_after=hex(queued),actual_slave_ACK=hex(ack),final_cold_phase=c.byte(0xf5af),owner=hex(c.word(0xf5aa))))
 guard_cases=0
 for enc,request,debug,gamemode,(owner,mode)in itertools.product((0,1,2,7,8),(0,1,2),(0,1),(12,0x8c),((0,0),(0x4250,2),(0x4250,0))):
  load(base);c.byte(0xff8d,enc);c.byte(0xf600,gamemode);c.word(0xfe08,debug);c.word(0x7b80,request);c.word(0x7b82,mode);c.word(0xf5aa,owner);c.byte(0xf5af,0);c.word(0xb900,seq);n.call('PublishTest')
  regs=n.call('Mars_ConsumeFrame');assert regs[1:]==n.last_regs[1:],('Consume preserved GPR',enc,request,debug,gamemode,owner,mode)
  n.call('ReadIO');value=c.word(0xb918)
  cold_intent=1<=enc<=7 and gamemode==12 and not debug and request==2
  owned=1<=enc<=7 and owner==0x4250 and mode==2
  should_consume=gamemode==12 and not cold_intent and not owned
  assert value==(seq|0x4000 if should_consume else seq),('Consume eligibility',enc,request,debug,gamemode,owner,mode,hex(value))
  guard_cases+=1
 report=dict(passed=True,guard_scope_cases=guard_cases,ModeRequest0_ordinary_and_debug_and_invalid_context_fallback=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),actual68000_consume_and_actualSH2_capture_validation=True,negative_original_deadlock_reproduced=True,guarded_actual_shader_swap_slave_ACK_and_cold_configure=True,consume_in_phase0_before_phase1=True,correctness_state_fixture_not_NTSC=True,cases=reports)
 (R/'32x/generated/test-boss-cold-consume-race.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

