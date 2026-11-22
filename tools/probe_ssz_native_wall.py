import os,struct,sys,json
from pathlib import Path
import test_spring2 as f
ROOT=Path(__file__).resolve().parents[1]
r=(ROOT/'TEMPfolder/ssz-left-blocked-native.ram').read_bytes();n=f.Native('auto',executor_address=0xA600);c=n.c
code=(ROOT/f'TEMPfolder/spring2-native-{os.getpid()}.bin').read_bytes()
for i,v in enumerate(r):c.byte(i,v)
for i,v in enumerate(code):c.byte(0xA600+i,v)
c.word(0xA3D0,0);c.word(0xA3D2,0)
# Native mailbox CPU already waits at A600; copied gameplay RAM supplies exact sensors.
def call(label,regs):
 values=[0]*15
 for k,v in regs.items():values[k]=v&0xffffffff
 values[13]=f.address(label)
 for i,v in enumerate(values):n.long(0xA400+i*4,v)
 token=c.word(0xA3D0)+1;c.word(0xA3D0,token)
 for _ in range(3):
  c.run(1)
  if c.word(0xA3D2)==token:break
 assert c.word(0xA3D2)==token
 return[n.readlong(0xA500+i*4)for i in range(15)]
rows=[]
for y in(332,333,334,336,353):
 for x in(392,394):
  out=call('FindWall',{2:y+8,3:(x-10)^15,5:14,6:0x800,8:0xffffd000,11:0xfffffff0,12:0xfffff768})
  rows.append(dict(x=x,y=y,sensorY=y+8,sensorX=(x-10)^15,left_distance=out[1]&65535,block=hex(out[4]&65535),profile=out[0]&255))
print(json.dumps(rows),flush=True)
(ROOT/'TEMPfolder/ssz-native-wall-sensors.json').write_text(json.dumps(rows,indent=2))
os._exit(0)
