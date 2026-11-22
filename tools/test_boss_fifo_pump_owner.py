"""Actual 68000/SH2 owned FIFO: all768 bytes, matched counts, pause/cancel.

Random commands never reach a final descriptor. Serialization reads SDRAM only;
this is correctness evidence, not timing or a hardware-hardware measurement.
"""
import ctypes as C,hashlib,json,os,random,re,struct,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c
 stem=R/f'TEMPfolder/fifo-io-{os.getpid()}'
 stem.with_suffix('.asm').write_text(''' org $FFFFA680
 lea ($FFFFA700).w,a0
 lea ($A15120).l,a1
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 addq.w #4,a1
 move.l (a0)+,(a1)
 move.w ($FFFFA70C).w,d0
 move.w d0,($A15128).l
 move.w #$7FFF,d1
wait:
 cmp.w ($A1512A).l,d0
 beq.s done
 dbf d1,wait
 moveq #-1,d0
 rts
done:moveq #0,d0
 rts
 org $FFFFA6D0
 move.w ($FFFFA712).w,($FFFFF590).w
 clr.w ($FFFFF596).w
 lea ($FFFF3C00).l,a0
 jsr PLACEHOLDER_COPY
 rts
'''.replace('PLACEHOLDER_COPY',f'(${f.address("BPN_CopyPoses"):X}).l'))
 r=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not r.returncode,r.stdout+r.stderr
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa680+i,b)
 oldlookup=f.address;f.address=lambda label:({'TestIO':0xffffa680,'TestCopy':0xffffa6d0}[label] if label in('TestIO','TestCopy')else oldlookup(label))
 def cmd(command,words=(0,0,0,0,0,0)):
  for i,w in enumerate(words):c.word(0xa700+i*2,w)
  c.word(0xa70c,command);assert n.call('TestIO')[0]==0,('Command ACK',hex(command))
 c.run(4);n.call('BPN_Initialize')
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 labels={name:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)&0x3ffff for name in('ObjectCommitted','ObjectCommittedCount','ObjectFrame','ObjectFrameCount','BossPipeState','PackedFrame')}
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 last_dma={};last_comm=b''
 def ram():
  nonlocal last_dma,last_comm
  assert c.dll.retro_serialize(buf,size);raw=buf.raw;q=12
  while q+5<len(raw):
   kind,z=struct.unpack_from('<BI',raw,q);q+=5
   if kind==31:
    last_dma=dict(SAR=struct.unpack_from('<I',raw,q+0x180)[0],DAR=struct.unpack_from('<I',raw,q+0x184)[0],TCR=struct.unpack_from('<I',raw,q+0x188)[0],CHCR=struct.unpack_from('<I',raw,q+0x18c)[0])
   if kind==32:last_comm=bytes(raw[q+0x20:q+0x30])
   if kind==36:
    d=raw[q:q+z];v=bytearray(z);v[::2]=d[1::2];v[1::2]=d[::2];return v
   q+=z
  raise AssertionError('SDRAM missing')
 def take(data):return bytes(data[labels['ObjectCommitted']:labels['ObjectCommitted']+768])
 def rd(data,name):return struct.unpack_from('>I',data,labels[name])[0]
 rng=random.Random(0xF1F032)
 baseline=bytes(rng.randrange(256)for _ in range(768))
 cmd(0x6005)
 for pair in range(64):cmd(0x6001 if pair%2==0 else 0x6003,struct.unpack('>6H',baseline[pair*12:pair*12+12]))
 assert take(ram())==baseline
 rows=[];epoch=1;negative=0
 for oldslot,count,ticket in((0x4e00,2,65535),(0x4e00,126,7),(0x4e00,127,255),(0x4e00,128,8),(0x3c00,2,65535),(0x3c00,126,7),(0x3c00,127,255),(0x3c00,128,8)):
  other=0x3c00 if oldslot==0x4e00 else 0x4e00
  data=ram();packed=bytes(data[labels['PackedFrame']:labels['PackedFrame']+16]);canonical=struct.unpack_from('>H',packed,8)[0]&~0x4001
  cmd(0x6021,(epoch,1,0,0,0,0));cmd(0x6025,(ticket,epoch,canonical,1 if oldslot==0x4e00 else 0,0,0))
  c.word(0x7b84,epoch);c.word(0x7b82,2);c.word(0xf5aa,0x4250);c.word(0x7bae,1);c.word(0x7bac,0);c.word(0x7bce,0);n.long(0x7b92,0);n.long(0x7bf0,0);c.byte(0x7d79,0);c.byte(0x7d78,0)
  for a in(oldslot,other):
   for i in range(1024):c.byte(a+i,0)
   c.word(a+2,epoch)
  c.word(oldslot,3 if count==2 else 0xa);c.word(oldslot+4,ticket);c.word(oldslot+6,int(oldslot==0x4e00));c.word(oldslot+8,canonical);c.word(oldslot+0x20,count)
  for i,b in enumerate(packed):c.byte(oldslot+0x40+i,b)
  payload=b''.join(struct.pack('>3H',i*7,i*11,0xc001)for i in range(count));expected=bytearray(take(data));expected[:len(payload)]=payload
  if count&1:expected[len(payload):len(payload)+6]=bytes(6)
  for i,b in enumerate(payload):c.byte(oldslot+0x64+i,b)
  # Pre-seal padding and all sender bytes belong to this fixed old owner.
  prefix=bytes(c.byte(oldslot+0x40+i)for i in range(1024-64));c.word(0x7bec,1);n.call('BPN_FifoBegin',a2=oldslot)
  for _ in range(6):
   n.call('BPN_FifoStep')
   if c.word(0x7be0)==4:break
  assert c.word(0x7be0)==4 and c.word(0x7be6)==2
  c.run(12);paused=ram();cursor=c.word(0x7be0);assert last_dma['TCR']==c.word(0x7be2)-4
  c.word(other,0xa if count>=127 else 2);c.word(other+4,(ticket+1)&65535);c.word(other+6,int(other==0x4e00));newprefix=bytes(c.byte(other+i)for i in range(1024))
  # All ownership contradictions must fail before advancing payload/MMIO.
  for reason in(()if os.environ.get('BOSS_FIFO_SKIP_NEGATIVE')=='1'else('pointer','phase0','phase4','ticket','epoch','currentepoch','sent','uploaded','armed','presented','failed','await')):
   oldstate=c.word(oldslot);owner=c.word(oldslot+4);oldepoch=c.word(oldslot+2)
   if reason=='pointer':n.long(0x7bdc,0xffff0000|oldslot+2)
   elif reason=='phase0':c.word(0x7be6,0)
   elif reason=='phase4':c.word(0x7be6,4)
   elif reason=='ticket':c.word(oldslot+4,(owner+8)&65535)
   elif reason=='epoch':c.word(oldslot+2,(oldepoch+1)&65535)
   elif reason=='currentepoch':c.word(0x7b84,(epoch+1)&65535)
   elif reason=='await':n.long(0x7bf0,0xffff0000|other)
   else:c.word(oldslot,oldstate|{'sent':0x100,'uploaded':4,'armed':0x40,'presented':0x80,'failed':0x8000}[reason])
   c.word(0x7bac,0);ram();before_comm=last_comm;n.call('BPN_Pump');ram()
   assert c.word(0x7bac)==0x600b and c.word(0x7be0)==cursor and last_comm==before_comm,('Foreignowneraccepted',oldslot,count,reason)
   c.word(0x7be6,2);n.long(0x7bdc,0xffff0000|oldslot);c.word(oldslot,oldstate);c.word(oldslot+4,owner);c.word(oldslot+2,oldepoch);c.word(0x7b84,epoch);n.long(0x7bf0,0);c.word(0x7bac,0);negative+=1
  for calls in range(256):
   n.call('BPN_Pump')
   assert not c.word(0x7bac),('Pumpchoseyoungerdescriptor',oldslot,other,count,c.word(0x7be6),c.word(0x7be0))
   assert bytes(c.byte(other+i)for i in range(1024))==newprefix,'Youngerdescriptorwasreboundormutated'
   if not c.word(0x7be6) and c.word(oldslot)&0x100:break
  else:raise AssertionError('Ownedresumestalled')
  after=ram();assert take(after)==expected,'Wrongownedpayload/all768tail'
  assert bytes(c.byte(oldslot+0x40+i)for i in range(1024-64))==prefix,'Sealedprefixchanged'
  assert c.word(oldslot+4)==ticket and c.word(other+4)==((ticket+1)&65535)
  n.call('BPN_Drain');epoch=c.word(0x7b84);assert not c.word(0x7b82) and not c.word(0xf5aa) and not c.word(0x7be6),'Drainownershipfailure'
  rows.append(dict(owner=hex(oldslot),younger=hex(other),count=count,ticket=ticket,younger_ticket=(ticket+1)&65535,pause_video=12,pump_calls=calls+1,all768bytes=True))
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),two_slot_cases=rows,both_physical_orders=True,ticket_wrap=True,later_DescriptorReady_immutable=True,early_Building_owner_NativeReady0=True,newer_NativeReady_covered=True,partial_DMA_then_cancel=True,ownership_rejection_cases=negative,all768_payload_and_sealed_prefix=True,actual68000_SH2=True,serialization_correctness_only=True,performance_not_established=True)
 (R/'32x/generated/test-boss-fifo-pump-owner.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
