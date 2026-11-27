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
 ready=8 if os.environ.get('BOSS_FIFO_NATIVE_READY')=='1' else 0
 original_call=n.call
 def checked_call(label,*args,**kwargs):
  result=original_call(label,*args,**kwargs)
  if label=='BPN_FifoStep':assert result[1:]==n.last_regs[1:],('FifoStep GPR',result,n.last_regs)
  return result
 n.call=checked_call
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
 org $FFFFA740
 moveq #0,d0
 move.b ($A15107).l,d0
 rts
'''.replace('PLACEHOLDER_COPY',f'(${f.address("BPN_CopyPoses"):X}).l'))
 r=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not r.returncode,r.stdout+r.stderr
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa680+i,b)
 oldlookup=f.address;f.address=lambda label:({'TestIO':0xffffa680,'TestCopy':0xffffa6d0,'ReadDREQ':0xffffa740}[label] if label in('TestIO','TestCopy','ReadDREQ')else oldlookup(label))
 rv0=0x880000<=oldlookup('BPN_FifoBegin')<0x900000
 def cmd(command,words=(0,0,0,0,0,0)):
  for i,w in enumerate(words):c.word(0xa700+i*2,w)
  c.word(0xa70c,command);assert n.call('TestIO')[0]==0,('Command ACK',hex(command))
 c.run(4);n.call('BPN_Initialize')
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 labels={name:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)&0x3ffff for name in('ObjectCommitted','ObjectCommittedCount','ObjectFrame','ObjectFrameCount','BossPipeState')}
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 last_dma={}
 def ram():
  nonlocal last_dma
  assert c.dll.retro_serialize(buf,size);raw=buf.raw;q=12
  while q+5<len(raw):
   kind,z=struct.unpack_from('<BI',raw,q);q+=5
   if kind==31:
    last_dma=dict(SAR=struct.unpack_from('<I',raw,q+0x180)[0],DAR=struct.unpack_from('<I',raw,q+0x184)[0],TCR=struct.unpack_from('<I',raw,q+0x188)[0],CHCR=struct.unpack_from('<I',raw,q+0x18c)[0])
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
 rows=[];epoch=1
 for count in range(129):
  before=ram();expected=bytearray(take(before));frame=bytes(before[labels['ObjectFrame']:labels['ObjectFrame']+768]);framecount=rd(before,'ObjectFrameCount')
  payload=bytes(rng.randrange(256)for _ in range(count*6));expected[:len(payload)]=payload
  if count&1:expected[len(payload):len(payload)+6]=bytes(6)
  cmd(0x6021,(epoch,1,0,0,0,0));cmd(0x6025,(count+1,epoch,0x20,0,0,0))
  c.word(0x7b84,epoch);c.word(0x7b82,2);c.word(0xf5aa,0x4250);c.word(0x7bae,1);c.word(0x7bac,0);c.word(0x7bce,0)
  c.word(0x3c00,1);c.word(0x3c02,epoch);c.word(0x3c04,count+1)
  for i,b in enumerate(payload):c.byte(0xc800+i,b)
  c.word(0xa712,count);n.call('TestCopy');c.word(0x3c00,2|ready)
  assert bytes(c.byte(0x3c64+i)for i in range(len(payload)))==payload
  if count:assert bytes(c.byte(0x3c64+len(payload)+i)for i in range(6*(count&1)+4))==bytes(6*(count&1)+4),'Pre-seal zero padding'

  if count==0:cmd(0x6005);calls=0
  else:
   c.word(0x7bec,0);n.call('BPN_FifoBegin',a2=0x3c00)
   if rv0:assert n.call('ReadDREQ')[0]&1==0,'FIFO switched fixed ROM execution out of RV0'
   calls=0
   while c.word(0x7be6) and calls<12:n.call('BPN_FifoStep');calls+=1
   assert not c.word(0x7be6) and not c.word(0x7bac),('FIFO pending',count,c.word(0x7be6),c.word(0x7be0))
   if rv0:assert n.call('ReadDREQ')[0]&1==0,'FIFO completion did not retain RV0'
  after=ram()
  assert take(after)==expected,('All768 byte parity',count,[(i,a,b)for i,(a,b)in enumerate(zip(take(after),expected))if a!=b][:8])
  assert rd(after,'ObjectCommittedCount')==count+(count&1)
  assert after[labels['ObjectFrame']:labels['ObjectFrame']+768]==frame and rd(after,'ObjectFrameCount')==framecount,'Unsealed binding rendered partial data'
  # ObjectFrame begins immediately after the768B buffer: it is an exact
  # full-size overrun canary as well as proof no partial snapshot was captured.
  n.call('BPN_Drain');epoch=c.word(0x7b84)
  assert not c.word(0x7b82) and not c.word(0xf5aa) and not c.word(0x7bac)
  assert not struct.unpack_from('>I',ram(),labels['BossPipeState'])[0]
  rows.append(dict(count=count,step_calls=calls,all768=True))
 partial=[];identity_rejections=0
 for count,cancel in((2,False),(126,False),(127,True),(128,True)):
  before=ram();expected=bytearray(take(before));frame=bytes(before[labels['ObjectFrame']:labels['ObjectFrame']+768]);framecount=rd(before,'ObjectFrameCount')
  payload=bytes(rng.randrange(256)for _ in range(count*6));expected[:len(payload)]=payload
  if count&1:expected[len(payload):len(payload)+6]=bytes(6)
  cmd(0x6021,(epoch,1,0,0,0,0));cmd(0x6025,(count+257,epoch,0x20,0,0,0))
  c.word(0x7b84,epoch);c.word(0x7b82,2);c.word(0xf5aa,0x4250);c.word(0x7bae,1);c.word(0x7bac,0);c.word(0x7bce,0)
  c.word(0x3c00,1);c.word(0x3c02,epoch);c.word(0x3c04,count+257)
  for i,b in enumerate(payload):c.byte(0xc800+i,b)
  c.word(0xa712,count);n.call('TestCopy');c.word(0x3c00,2|ready)

  c.word(0x7bec,1);n.call('BPN_FifoBegin',a2=0x3c00)
  for _ in range(3):
   n.call('BPN_FifoStep')
   if c.word(0x7be0)==4:break
  assert c.word(0x7be0)==4 and c.word(0x7be6)==2,('First4word pause',count,c.word(0x7be0),c.word(0x7be6))
  cursor=c.word(0x7be0);owned_slot=bytes(c.byte(0x3c00+i)for i in range(4608));c.run(12)
  assert c.word(0x7be0)==cursor and c.word(0x7be6)==2,'Paused FIFO lost ownership'
  assert bytes(c.byte(0x3c00+i)for i in range(4608))==owned_slot,'Paused immutable slot changed'
  paused=ram();paused_dma=dict(last_dma);assert paused_dma['TCR']==c.word(0x7be2)-4 and paused_dma['CHCR']&3==1,('Paused DMA registers',count,paused_dma)
  if cancel:
   field=0x3c04 if count==127 else 0x3c02;original=c.word(field)
   c.word(field,(original+(8 if count==127 else 1))&65535)
   n.call('BPN_FifoStep')
   assert c.word(0x7bac)==0x600b and c.word(0x7be0)==4,'Foreign full ticket/epoch accepted'
   c.word(field,original);c.word(0x7bac,0);identity_rejections+=1
  assert paused[labels['ObjectFrame']:labels['ObjectFrame']+768]==frame and rd(paused,'ObjectFrameCount')==framecount
  for calls in range(256):
   n.call('BPN_Drain' if cancel else'BPN_FifoStep')
   if not c.word(0x7be6):break
  assert not c.word(0x7be6) and not c.word(0x7bac),('Resume/cancel failed',count,cancel,c.word(0x7be0))
  assert take(ram())==expected,('Partial resumed bytes',count,cancel)
  assert bytes(c.byte(0x3c40+i)for i in range(4608-64))==owned_slot[64:],'Sender mutated sealed payload'
  if not cancel:n.call('BPN_Drain')
  epoch=c.word(0x7b84)
  assert not c.word(0x7b82) and not c.word(0xf5aa)
  assert ram()[labels['ObjectFrame']:labels['ObjectFrame']+768]==frame
  partial.append(dict(count=count,paused_video_frames=12,finish_then_cancel=cancel,step_calls=calls+1,paused_DMA=paused_dma,completed_DMA=dict(last_dma)))
 report=dict(passed=True,RV0_policy_checked=rv0,NativeReady=bool(ready),FifoStep_GPR_preserved=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),all_counts=129,actual_producer_copy_and_preseal_padding=True,full_ticket_epoch_rejections=identity_rejections,all768_committed_bytes=True,pair_count_odd_padding=True,full768_frame_canary=True,partial=partial,actual_68000_SH2=True,hardware_FIFO_configuration_follows_manual=True,physical_hardware_not_tested=True,serialization_correctness_only=True,NTSC_not_established=True)
 (R/f'32x/generated/test-boss-owned-fifo-{report["rom_sha256"][:8]}-ready{int(bool(ready))}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

