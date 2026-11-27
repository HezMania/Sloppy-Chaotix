"""Selected build/resource audit for the resident Super bank."""
import json,struct,hashlib
import test_super_sonic as t
from build_32x_cttz import lz4_decode

def main():
 image=t.ROM.read_bytes();payload=(t.ROOT/'32x/generated/super-sonic.bin').read_bytes();report=t.report
 assert len(image)==0x400000
 checksum=sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535
 assert checksum==struct.unpack_from('>H',image,0x18e)[0]
 assert len((t.ROOT/'32x/generated/sh2.bin').read_bytes())<=0x3f200
 base=t.address('SuperData');base=base-0x880000 if base>=0x880000 else base
 assert image[base:base+len(payload)]==payload
 decoded=lz4_decode(payload[4:],struct.unpack_from('>I',payload)[0]);assert len(decoded)==21792 and len(decoded)<=22000
 lists=0;private=0
 for profile in report['profiles']:
  for time,start in enumerate(profile['lists']):
   cursor=start;destinations=[]
   while True:
    dest,source,count=struct.unpack_from('>III',payload,cursor);cursor+=12
    if not dest:break
    if source&0x80000000:source=cursor+source-0x100000000;assert 0<=source<len(payload)
    else:assert 0x6000000<=source<0x6040000
    assert 0x6000000<=dest<0x6040000
    if count==0xfffffffd:
     length=struct.unpack_from('>I',payload,source)[0]
     assert len(lz4_decode(payload[source+4:],length))==length
     assert dest+length<=0x603f200
    destinations.append(dest)
   lists+=1
  for time in range(4):
   slots=[profile['wet'][time][i]for i in profile['fur']];assert len(set(slots))==4 and 0 not in slots;private+=4
  assert profile['wet'][0][241]!=0,'Opaque black became transparent'
 assert t.address('v_super_active')==0xfffff7f4 and t.address('v_blue_ring')==0xfffff7f2
 result=dict(passed=True,rom_sha256=hashlib.sha256(image).hexdigest(),checksum=checksum,profiles=len(report['profiles']),bank_lists=lists,private_fur_entries_checked=private,renderer_bytes=len((t.ROOT/'32x/generated/sh2.bin').read_bytes()),super_ROM_bytes=len(payload),additional_actor_SDRAM_bytes=0)
 (t.OUT/'super-resources.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
if __name__=='__main__':main()
