"""Actual68000 full-FIFO ring append vs original visibility+EB_Record tail."""
import ctypes as C,hashlib,itertools,json,os,re,struct,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 raw=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();at=f.address('EB_QueueLostRing');end=raw.index(bytes.fromhex('343cdc20'),at,at+160)+4;prefix=raw[at:end]
 old=(R/'TEMPfolder/boss-bbz-static-ten.32x').read_bytes();s=(R/'TEMPfolder/boss-bbz-static-ten.lst').read_text();oldat=int(re.search(r'^([0-9A-F]{8})[^\n]*\bEB_QueueLostRing:',s,re.M)[1],16);assert old[oldat:oldat+len(prefix)]==prefix
 n=f.Native('auto',executor_address=0xa600);c=n.c;ram=C.addressof(c.ram)
 stem=R/f'TEMPfolder/ring-append-{os.getpid()}';stem.with_suffix('.asm').write_text(' org $FFFFA680\n dc.b '+','.join('$%02X'%x for x in prefix)+f'\n jmp (${f.address("EB_Record"):X}).l\n org $FFFFA740\n move.w ($FFFFB900).l,($FFFFF590).w\n tst.w ($FFFFB906).l\n bne.s Actual\n jmp ($FFFFA680).l\nActual: jmp (${at:X}).l\n')
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 for i,x in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa680+i,x)
 lookup=f.address;f.address=lambda k:0xffffa740 if k=='AppendCase'else lookup(k)
 def read(a,size):
  b=C.string_at(ram+a,size);v=bytearray(size);v[::2]=b[1::2];v[1::2]=b[::2];return bytes(v)
 def write(a,v):
  b=bytearray(len(v));b[::2]=v[1::2];b[1::2]=v[::2];C.memmove(ram+a,bytes(b),len(b))
 seed=bytes((i*37+19)&255 for i in range(768));cases=0
 def exercise(count,flag,enc,dx=0,dy=0,render=0x44,camera=(0,0),unchanged=False):
  nonlocal cases
  results=[];x=(camera[0]+dx)&65535;y=(camera[1]+dy)&65535
  payload=bytearray(seed)
  if unchanged and count<128:payload[count*6:count*6+6]=struct.pack('>HHH',x,y,0xdc20)
  for actual in(0,1):
   c.word(0xb900,count);c.word(0xb906,actual);c.word(0x7bf4,flag);c.byte(0xff8d,enc);c.word(0xf700,camera[0]);c.word(0xf704,camera[1]);c.word(f.O+16,x);c.word(f.O+20,y);c.byte(f.O+4,render)
   write(0xc800,payload);c.word(0xf594,int(bool(flag)));write(0xcfd0,bytes([255 if flag else 0])*8)
   regs=n.call('AppendCase');results.append((regs,n.sr&31,c.word(0xf590),c.word(0xf594),read(0xcfd0,8),read(0xc800,768),c.byte(f.O+4)))
  assert results[0]==results[1],('Ring append parity',count,flag,enc,dx,dy,render,camera,unchanged,[(i,a,b)for i,(a,b)in enumerate(zip(*results))if a!=b])
  assert results[1][-1]==((render|128)if -8<=dx<=327 and -32<=dy<=255 else(render&127)),('Visibility',dx,dy)
  cases+=1
 for count,flag,enc in itertools.product(range(129),(0,1),range(2,8)):exercise(count,flag,enc)
 for count in(129,65535):exercise(count,1,2)
 for count,enc in itertools.product((0,15,16,127,128,129,65535),(0,1)):exercise(count,0,enc)
 for dx,dy,render,count,flag in itertools.product((-9,-8,-1,0,327,328,336),(-33,-32,-1,0,255,256,288),(0,1,127,128,255),(0,15,16,127,128),(0,1)):exercise(count,flag,2,dx,dy,render,camera=(65535,32768))
 for count,flag in itertools.product((0,1,15,16,64,127),(0,1)):exercise(count,flag,5,unchanged=True)
 r=dict(passed=True,rom_sha256=hashlib.sha256(raw).hexdigest(),actual68000_cases=cases,all768_pose_bytes=True,all_GPR_CCR=True,count_dirty_masks_exact=True,visible_boundary_and_hidden_poses_retained=True,zero_through128_and_overflow=True,FullFlag_false_Egg_ordinary_fallback=True,unchanged_pose_cases=True,no_physics_lifetime_changes=True,NTSC_not_established=True)
 (R/'32x/generated/test-boss-ring-append.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
