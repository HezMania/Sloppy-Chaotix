"""Actual CPU captured World row/column GPR/SR and owned-stream contracts."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]

def main():
 n=f.Native('auto');c=n.c;c.byte(0xff8d,6);c.byte(0x7d7e,1)
 layout=f.address('v_lvllayout')&65535
 c.word(layout+2,4);c.word(layout+6,16)
 for i in range(0,128,4):c.word(layout+10+i,0x9000)
 for i in range(256):c.byte(0x9000+i,0)
 for i in range(8):c.byte(0x1000+i,0)
 rows=[]
 for name in('World_StreamPackedRow','World_StreamPackedColumn'):
  for x,y in((0,0),(16,112),(496,240),(-16,-16),(32752,-32768),(-32768,32752)):
   n.call('BP_MD_Begin',a0=0x3c00)
   regs=[(0x13579bdf+i*0x1020304)&0xffffffff for i in range(15)]
   regs[2]=0x6000;regs[4]=y&65535;regs[5]=x&65535;regs[6]=7
   regs[11]=0xffff1000;regs[12]=0xffff0000|layout+10;regs[13]=f.address(name)
   for i,v in enumerate(regs):n.long(0xa400+i*4,v)
   token=(c.word(0xa3d0)+1)&65535;c.word(0xa3d0,token)
   for _ in range(4):
    c.run(1)
    if c.word(0xa3d2)==token:break
   assert c.word(0xa3d2)==token,('Stream call stalled',name,x,y)
   out=[n.readlong(0xa500+i*4)for i in range(15)]
   assert out==regs,(name,x,y,[(i,hex(a),hex(b))for i,(a,b)in enumerate(zip(regs,out))if a!=b])
   sr=c.word(0xa53c);n.call('BP_MD_End')
   used=c.word(0x3c0c);assert 0x400<used<=0x1200 and not c.word(0x7d18)
   rows.append(dict(name=name,x=x,y=y,all_GPR_preserved=True,sr=sr,stream=bytes(c.byte(0x4000+i)for i in range(used-0x400)).hex()))
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),cases=rows,performance_verified=False)
 tag=os.environ.get('BOSS_BUS_ABI_TAG','current')
 (R/f'32x/generated/test-boss-stream-bus-abi-{tag}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)

if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
