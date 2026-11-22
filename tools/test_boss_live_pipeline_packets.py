"""Correctness-only live Mode2 packets, deferred upload and exact GPU receipt.

Serialization is used to inspect SDRAM, so this is not performance evidence.
Real boss/player handlers run; health, phases and attacks are not substituted.
"""
import ctypes as C,functools,hashlib,json,os,re,struct,sys,traceback
from pathlib import Path
import test_sound as em
from test_level_entry import request_stage
from test_32x_sonic import address
address=functools.lru_cache(None)(address)
R=Path(__file__).resolve().parents[1];STAGES={3:0x304,5:0x604,7:0x800}
def main(enc=3,frames=180):
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
 c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 request_stage(c,STAGES[enc],encounter=enc)
 live=0
 for _ in range(1800):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  live=live+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
  if live==120:break
 assert live==120
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 names=['ObjectCommitted','ObjectCommittedCount','ObjectFrame','ObjectFrameCount','BossPipeState']
 labels={n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)&0x3ffff for n in names}
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def ram():
  assert c.dll.retro_serialize(buf,size);raw=buf.raw;q=12
  while q+5<len(raw):
   kind,z=struct.unpack_from('<BI',raw,q);q+=5
   if kind==36:
    d=raw[q:q+z];v=bytearray(z);v[::2]=d[1::2];v[1::2]=d[::2];return v
   q+=z
  raise AssertionError('SDRAM absent')
 def read(a,z):return bytes(c.byte(a+i)for i in range(z))
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 c.word(0x7bd0,1);c.word(0x7bda,1 if os.environ.get("BOSS_PIPELINE_FIFO")=="1" else 0);c.word(0x7b80,2)
 previous_ticket=None;expected=None;checks=full=immutable=deferred=bursts=peak_live_rings=peak_ring_records=0;counts=[];held=None;restore=None;native_base=None;irq_baselines=0
 for frame in range(frames):
  if frame==40:c.word(0x7bae,0) # explicit temporary receiver-publication deferral
  if frame==20:
   actor=next(a for a in range(0xd940,0xf500,74)if not ptr(a))
   for i in range(74):c.byte(actor+i,0)
   callback=address('RingLoss');c.word(actor,callback>>16);c.word(actor+2,callback);c.word(actor+16,c.word(0xd010));c.word(actor+20,c.word(0xd014)-24);c.word(0xfe20,99);bursts+=1
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  assert not c.word(0x7bac),('Native pipeline fault',frame,hex(c.word(0x7bac)))
  frame_ram=ram()
  raw_count=min(128,struct.unpack_from('>I',frame_ram,labels['ObjectCommittedCount'])[0])
  if frame>=20:peak_ring_records=max(peak_ring_records,sum((struct.unpack_from('>H',frame_ram,labels['ObjectCommitted']+i*6+4)[0]&0x80ff)==0x8020 for i in range(raw_count)))
  peak_live_rings=max(peak_live_rings,sum(ptr(a)==address('RingLoss') and c.byte(a+5)==2 for a in range(0xd940,0xf500,74)))
  for candidate in (0x3c00,0x4e00):
   if c.word(candidate)&2 and not c.word(candidate)&0x10 and not(c.word(0x7d00)==0x4d44 and ptr(0x7d0c)==(0xffff0000|candidate)):
    peak_ring_records=max(peak_ring_records,sum((c.word(candidate+0x64+i*6+4)&0x80ff)==0x8020 for i in range(min(128,c.word(candidate+0x20)))))
  if frame>=40 and restore is None:
   candidate=next((a for a in(0x3c00,0x4e00)if c.word(a)&0x8 and not c.word(a)&0x4),None)
   if candidate and held is None:held=(candidate,read(candidate,4608),c.word(0xfe04),frame)
   elif held:
    assert read(held[0],4608)==held[1] and c.word(0xfe04)==held[2],('Deferred producer overwritten',frame)
    if frame-held[3]>=3:c.word(0x7bae,1);restore=frame;deferred+=1
  ticket=c.word(0x7b98)
  slot=next((a for a in(0x3c00,0x4e00)if c.word(a+4)==ticket and c.word(a)&4 and not c.word(a)&0x10),None)
  if slot is None or ticket==previous_ticket:continue
  overwriting=c.word(0x7d00)==0x4d44 and ptr(0x7d0c)==(0xffff0000|slot)
  count=c.word(slot+0x20);assert count<=128
  if overwriting:
   if native_base is None:continue
   # The IRQ still owns this frame, so next simulation cannot have reused
   # C800. Validate lineage and no native Sonic-art fallback before reading it.
   assert c.word(0xfe04)==(native_base+ticket)&65535 and c.word(0xf590)==count and not c.byte(0xf767),('IRQ source snapshot ownership',frame,ticket)
   payload=read(0xc800,count*6)+(bytes(6)if count&1 else bytes());irq_baselines+=1
  else:
   payload=read(slot+0x64,(count+(count&1))*6)
   if native_base is None:native_base=(c.word(0xfe04)-ticket)&65535
   assert c.word(0xfe04)==(native_base+ticket)&65535,('Native frame lineage',frame,ticket)
  r=frame_ram;at=labels['ObjectCommitted'];actual=bytes(r[at:at+768]);n=struct.unpack_from('>I',r,labels['ObjectCommittedCount'])[0]
  assert n==count+(count&1),('GPU count',frame,ticket,count,n)
  if actual[:len(payload)]!=payload:
   failure=dict(rom_sha256=hashlib.sha256(image).hexdigest(),native_callback_stage_request=True,frame=frame,ticket=ticket,count=count,slot=hex(slot),mask=read(slot+0x28,8).hex(),previouscount=c.word(slot+0x22),restore=restore,deferred=deferred,differences=[dict(offset=i,actual=actual[i],expected=payload[i],pair=i//12,dirty=bool(c.byte(slot+0x28+(i//12)//8)&(1<<((i//12)&7))))for i in range(len(payload))if actual[i]!=payload[i]],payload=payload.hex(),committed=actual.hex())
   (R/f'TEMPfolder/live-packet-failure-{enc}.json').write_text(json.dumps(failure,indent=2));raise AssertionError(('Live owned receipt',frame,ticket,count,failure['differences'][:8]))
  if expected is not None and ticket==(previous_ticket+1)&65535:
   expected[:len(payload)]=payload
   assert actual==expected,('All768 live committed bytes',frame,ticket,count)
   full+=1
  expected=bytearray(actual);previous_ticket=ticket;checks+=1;counts.append(count)
  bp=labels['BossPipeState'];active=struct.unpack_from('>I',r,bp+28)[0];active_ticket=struct.unpack_from('>I',r,bp+32)[0];pending=struct.unpack_from('>I',r,bp+20)[0]
  if active and active_ticket==ticket and not pending:
   visible=b''.join(payload[i:i+6]for i in range(0,len(payload),6)if payload[i+4:i+6]!=bytes(2));nf=struct.unpack_from('>I',r,labels['ObjectFrameCount'])[0]
   assert nf==len(visible)//6 and bytes(r[labels['ObjectFrame']:labels['ObjectFrame']+len(visible)])==visible,('Immutable active GPU frame',ticket)
   immutable+=1
 dma_diag={};q=12;raw=buf.raw
 while q+5<len(raw):
  k,z=struct.unpack_from('<BI',raw,q);q+=5
  if k==31:dma_diag['slave_DMA']=[hex(struct.unpack_from('<I',raw,q+o)[0])for o in(0x180,0x184,0x188,0x18c,0x1b0)]
  if k==32:dma_diag['32X_regs']=[hex(w)for w in struct.unpack_from('<32H',raw,q)]
  if k==29:dma_diag['slave_PC']=hex(struct.unpack_from('<I',raw,q+64)[0])
  q+=z
 diagnostics=dict(dma=dma_diag,native=c.word(0xfe04),fault=c.word(0x7bac),owner=c.word(0xf5aa),configured=c.word(0x7bae),transport=c.word(0x7bce),fifo_slot=ptr(0x7bdc),fifo_cursor=c.word(0x7be0),fifo_words=c.word(0x7be2),fifo_phase=c.word(0x7be6),slot_states=[c.word(a)for a in(0x3c00,0x4e00)],bp=[struct.unpack_from('>I',frame_ram,labels['BossPipeState']+i*4)[0]for i in range(15)])
 assert checks>=20 and full>=10 and deferred==1 and bursts==1 and peak_live_rings>=32 and peak_ring_records>=32,(checks,full,deferred,bursts,peak_live_rings,peak_ring_records,diagnostics)
 report=dict(passed=True,rom_sha256=hashlib.sha256(image).hexdigest(),encounter=enc,frames=frames,live_owned_receipts=checks,all768_byte_checks=full,immutable_active_frame_checks=immutable,irq_owned_source_baseline_checks=irq_baselines,deferred_upload_preserved=deferred,real_ring_bursts=bursts,peak_live_ring_actors=peak_live_rings,peak_committed_ring_draw_records=peak_ring_records,observed_counts=sorted(set(counts)),performance_not_established=True,uses_correctness_only_serialization=True)
 (R/f'32x/generated/test-boss-live-packets-{enc}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main(*(int(x)for x in sys.argv[1:]));sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
