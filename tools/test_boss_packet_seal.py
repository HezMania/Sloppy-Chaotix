"""Actual68000 immutable packet seal and deferred same-slot reseal refusal."""
import hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c
 def read(a,z):return bytes(c.byte(a+i)for i in range(z))
 def call(seq,changed=False):
  regs=[0x11330000+i*0x10101 for i in range(15)];regs[1]=seq;regs[4]=0x1234;regs[5]=0xa400;regs[6]=0x5678;regs[7]=0x9abc;regs[11]=0x1ab;regs[12]=0x4000;regs[13]=f.address('BPN_CapturePacket')
  if changed:regs[4:8]=[0xaaaa,0xbbbb,0xcccc,0xdddd]
  for i,v in enumerate(regs):n.long(0xa400+i*4,v)
  token=(c.word(0xa3d0)+1)&65535;c.word(0xa3d0,token)
  for _ in range(3):
   c.run(1)
   if c.word(0xa3d2)==token:break
  assert c.word(0xa3d2)==token
  actual=[n.readlong(0xa500+i*4)for i in range(15)]
  assert actual==regs,('Packet GPR preservation',actual,regs)
 cases=0
 for count in (0,1,2,3,15,16,17,31,32,63,64,65,95,96,127,128):
  for i in range(4608):c.byte(0x3c00+i,0x66)
  c.word(0x3c00,1);n.long(0x7b8a,0xffff3c00);c.word(0x7bae,0);c.byte(0xff8d,3);c.word(0xf596,0)
  c.word(0xf590,count);c.word(0xf592,7);c.word(0xf594,1);c.word(0xf598,0)
  mask=bytes([0x55,0xaa,1,2,3,4,5,6])
  for i,b in enumerate(mask):c.byte(0xcfd0+i,b)
  payload=bytes((i*37+count)&255 for i in range(count*6))
  for i,b in enumerate(payload):c.byte(0xc800+i,b)
  c.word(0xf700,0x1234);c.word(0xf704,0x567);call(0x1a0e)
  first=read(0x3c00,4608)
  assert c.word(0x3c00)==3 and c.word(0xf598)==1
  assert first[0x40:0x50]==struct.pack('>8H',0x1234,0xa400,0x5678,0x9abc,0x1a0e,0,0xd234,0xb567)
  assert first[0x64:0x64+len(payload)]==payload
  if count&1:assert first[0x64+len(payload):0x64+len(payload)+6]==bytes(6)
  assert c.word(0x3c20)==count and c.word(0x3c22)==7 and first[0x28:0x30]==mask
  assert c.word(0xf592)==count and c.word(0xf594)==0 and read(0xcfd0,8)==bytes(8)
  for i in range(768):c.byte(0xc800+i,0x99)
  for i in range(8):c.byte(0xcfd0+i,0xff)
  c.word(0xf590,17);c.word(0xf592,99);c.word(0xf594,1);c.word(0xf700,0xaaaa);c.word(0xf704,0xbbbb)
  call(0x7e0c,True)
  assert read(0x3c00,4608)==first,('Resealed immutable slot',count)
  assert c.word(0xf592)==99 and c.word(0xf594)==1 and read(0xcfd0,8)==b'\xff'*8,('Reacknowledged later producer',count)
  cases+=1
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),cases=cases,all16descriptor_bytes=True,all_owned_pose_bytes=True,zero_odd_and128_records=True,dirty_mask_copied_acknowledged_once=True,deferred_same_slot_reseal_refused=True,GPR_preserved=True,performance_not_established=True)
 (R/'32x/generated/test-boss-packet-seal.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
