"""Actual native owned-slot delta helper: full committed-buffer parity.

Random packet payloads are never rendered: the original disabled-layer frame
path captures the completed object snapshot, then acknowledges the frame.
"""
import ctypes as C,hashlib,json,os,random,re,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_level_entry import request_stage
from test_32x_sonic import address
R=Path(__file__).resolve().parents[1]
def main():
 path=Path(os.environ['ENGINE_TEST_ROM']);variant='native-owned-delta';em.test_rom=lambda:path.read_bytes()
 c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in (0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 c.word(0xff84,1);request_stage(c,0x304,encounter=3);c.run(600)
 assert c.byte(0xf600)==12 and c.byte(0xff8d)==3
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];c.dll.retro_unserialize.restype=C.c_bool
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 labels={n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)&0x3ffff for n in ('ObjectCommitted','ObjectCommittedCount','ObjectFrame','ObjectFrameCount')}
 def state():assert c.dll.retro_serialize(buf,size);return bytearray(buf.raw)
 def ramview(raw):
  q=12
  while q+5<len(raw):
   kind,n=struct.unpack_from('<BI',raw,q);q+=5
   if kind==36:
    d=raw[q:q+n];v=bytearray(n);v[::2]=d[1::2];v[1::2]=d[::2];return v
   q+=n
  raise AssertionError('SH2 RAM chunk absent')
 # Finish any preceding object worker before measuring standalone exchanges.
 # A bounded sender is allowed to time out if injected midway through a live
 # prior render; that is not the transfer encoding being isolated here.
 freeze=bytes.fromhex('46FC270033FC400700A1512860FE')
 for i,b in enumerate(freeze):c.byte(0x7c00+i,b)
 raw=state();p=12
 while p+5<len(raw):
  kind,n=struct.unpack_from('<BI',raw,p);p+=5
  if kind==1:struct.pack_into('<I',raw,p+64,0xff7c00);struct.pack_into('<I',raw,p+68,0x2700);break
  p+=n
 assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),size)
 c.run(4)
 initial=state();rng=random.Random(0x32c0b1);rows=[];seq=0
 def transfer(payload,changed,previous,cancel=False):
  nonlocal seq
  count=len(payload)//6
  before=ramview(state());expected=bytearray(before[labels['ObjectCommitted']:labels['ObjectCommitted']+768])
  expected[:len(payload)]=payload
  if count&1:expected[len(payload):len(payload)+6]=bytes(6)
  for i,b in enumerate(payload):c.byte(0xc800+i,b)
  c.word(0xf590,count);c.word(0xf592,previous);c.word(0xf594,1)
  bits=sum(1<<i for i in changed)
  for i in range(8):c.byte(0xcfd0+i,(bits>>(i*8))&255)
  c.word(0xf596,0);c.word(0xf5e2,0);c.word(0xf59c,0)
  seq=(seq+2)&14
  code=bytes.fromhex('46FC270031F900C00008F5E4')+struct.pack('>HI',0x4eb9,address('Mars_SendObjects'))+bytes.fromhex('31F900C00008F5E631C0F5E0')+struct.pack('>HHI',0x33fc,0xa400,0xa15122)+struct.pack('>HHI',0x33fc,seq,0xa15128)+bytes.fromhex('31FC0001F5E260FE')
  if previous==count:
   for i,b in enumerate(payload):c.byte(0x3c64+i,b)
   c.word(0x3c20,count)
   for i in range(8):c.byte(0x3c28+i,(bits>>(i*8))&255)
   c.word(0x7bac,0)
   # The source object snapshot is already owned; the helper reads slot bytes.
   code=bytes.fromhex('46FC270033FC400700A1512831F900C00008F5E4')+struct.pack('>HI',0x247c,0xffff3c00)+struct.pack('>HH',0x383c,count)+bytes.fromhex('7000')+struct.pack('>HI',0x4eb9,address('BPN_UploadDelta'))+bytes.fromhex('31F900C00008F5E631C0F5E0')+struct.pack('>HHI',0x33fc,0xa400,0xa15122)+struct.pack('>HHI',0x33fc,seq,0xa15128)+bytes.fromhex('31FC0001F5E260FE')
  if cancel:
   rv=0 if 0x880000<=address('BPN_UploadDelta')<0x900000 else 1
   stem=R/f'TEMPfolder/boss-fifo-cancel-{os.getpid()}'
   stem.with_suffix('.asm').write_text(f''' org $FFFF7C00
 move.w #$2700,sr
 move.w #128,($A15120).l
 move.w #384,($A15122).l
 move.b #{rv},($A15107).l
 move.w #384,($A15110).l
 move.b #{4|rv},($A15107).l
 move.w #$600B,($A15128).l
 move.w #511,d1
WaitStart:
 cmpi.w #$600B,($A1512A).l
 beq.s Started
 dbf d1,WaitStart
 bra.s Failed
Started:
 move.w #2,($FFFFF5E8).w
 move.w #$1234,($A15112).l
 move.w #$5678,($A15112).l
 move.w #$9ABC,($A15112).l
 move.w #$DEF0,($A15112).l
 move.b #{rv},($A15107).l
 move.w #$600D,($A15128).l
 move.w #511,d1
WaitCancel:
 cmpi.w #$600D,($A1512A).l
 beq.s Cancelled
 dbf d1,WaitCancel
Failed:
 move.w #-1,($FFFFF5E0).w
 bra.s Complete
Cancelled:
 move.w #3,($FFFFF5E8).w
 clr.w ($FFFFF5E0).w
Complete:
 move.w #$A400,($A15122).l
 move.w #{seq},($A15128).l
 move.w #1,($FFFFF5E2).w
Stopped: bra.s Stopped
''')
   p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
   assert p.returncode==0,p.stdout+p.stderr
   code=stem.with_suffix('.bin').read_bytes()
  for i,b in enumerate(code):c.byte(0x7c00+i,b)
  raw=state();p=12
  while p+5<len(raw):
   kind,n=struct.unpack_from('<BI',raw,p);p+=5
   if kind==1:struct.pack_into('<I',raw,p+64,0xff7c00);struct.pack_into('<I',raw,p+68,0x2700);break
   p+=n
  assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),size)
  c.run(3);assert c.word(0xf5e2)==1,('hook',count)
  raw=state();p=12;ram=None
  while p+5<len(raw):
   kind,n=struct.unpack_from('<BI',raw,p);p+=5
   if kind==36:
    d=raw[p:p+n];ram=bytearray(n);ram[::2]=d[1::2];ram[1::2]=d[::2];break
   p+=n
  assert ram[labels['ObjectCommitted']:labels['ObjectCommitted']+768]==expected,('All768 committed bytes',count,changed)
  committed=struct.unpack_from('>I',ram,labels['ObjectCommittedCount'])[0]
  captured=struct.unpack_from('>I',ram,labels['ObjectFrameCount'])[0]
  if cancel and c.word(0xf5e0):
   (R/'TEMPfolder/boss-fifo-cancel-failure.state').write_bytes(raw)
   q=12;pcs={}
   while q+5<len(raw):
    kind,n=struct.unpack_from('<BI',raw,q);q+=5
    if kind in (26,29):pcs[str(kind)]=hex(struct.unpack_from('<I',raw,q+64)[0])
    q+=n
   print('CANCEL_CPU_PCS',pcs,flush=True)
  assert c.word(0xf5e0)==0 and c.word(0xf59c)==0,('transfer timeout',count,c.word(0xf5e0),c.word(0xf59c),'cancel',cancel,'stage',c.word(0xf5e8))
  assert not c.word(0x7bac),('Owned delta fault',c.word(0x7bac))
  assert committed in (count,count+(count&1)),('count',count,committed)
  assert ram[labels['ObjectCommitted']:labels['ObjectCommitted']+len(payload)]==payload,('committed bytes',count)
  if committed>count:assert ram[labels['ObjectCommitted']+len(payload):labels['ObjectCommitted']+committed*6]==bytes((committed-count)*6),('padding',count)
  visible=b''.join(payload[i:i+6]for i in range(0,len(payload),6)if payload[i+4:i+6]!=b'\0\0')
  assert captured==len(visible)//6 and ram[labels['ObjectFrame']:labels['ObjectFrame']+len(visible)]==visible,('captured bytes',count,captured,committed)
  return dict(count=count,changed_pairs=len(changed),committed=committed,captured=captured,timeouts=0,start_HV=hex(c.word(0xf5e4)),end_HV=hex(c.word(0xf5e6)))
 for count in (0,1,2,3,15,16,17,31,32,63,64,65,95,96,127,128):
  assert c.dll.retro_unserialize(C.create_string_buffer(bytes(initial)),size)
  seq=c.word(address('v_mars_seq')&65535)&14
  payload=bytes(rng.randrange(256)for _ in range(count*6));pairs=(count+1)//2
  rows.append(transfer(payload,set(range(pairs)),-1))
  for step in range(3):
   changed=set(rng.sample(range(pairs),min(pairs,1+step*3))) if pairs else set()
   new=bytearray(payload)
   for pair in changed:
    for i in range(pair*12,min(pair*12+12,len(new))):new[i]=rng.randrange(256)
   payload=bytes(new);rows.append(transfer(payload,changed,count))
 report=dict(variant=variant,diagnostic_only=variant!='pairs',rom_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),cases=len(rows),actual_68000_and_SH2=True,byte_exact_committed_and_captured=True,all768_committed_bytes=True,zero_odd_and_count_change=True,rows=rows,passed=True)
 (R/f'32x/generated/test-boss-transfer-{variant}.json').write_text(json.dumps(report,indent=2));print(json.dumps({k:v for k,v in report.items()if k!='rows'}))
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
