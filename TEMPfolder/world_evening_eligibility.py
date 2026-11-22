"""Actual68000 World selection/clock/ownership contracts against original rules."""
import hashlib,itertools,json,os,struct,subprocess,sys,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as lookup
ROOT=Path.cwd();address=lru_cache(None)(lookup);P=0xD000;Q=P+16*74;O=P+60*74;C=O+74

def scenario(region='auto'):
 path=Path(os.environ['WORLD_TEST_ROM']).resolve();image=path.read_bytes();em.test_rom=lambda:image
 stem=ROOT/f'TEMPfolder/world-native-harness-{region}'
 stem.with_suffix('.asm').write_text(''' org $FFFFA300
 move.w #$2700,sr
wait:
 move.w ($FFFFA3D0).w,d0
 cmp.w ($FFFFA3D2).w,d0
 beq.s wait
 move.w d0,($FFFFA3DA).w
 movem.l ($FFFFA400).w,d0-d7/a0-a6
 jsr (a5)
 movem.l d0-d7/a0-a6,($FFFFA500).w
 move.w sr,($FFFFA53C).w
 move.w ($FFFFA3DA).w,($FFFFA3D2).w
 bra.s wait
''')
 result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert result.returncode==0,result.stdout+result.stderr
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 def blank(a):
  for n in range(74):c.byte(a+n,0)
 c.run(720);c.word(0xFF84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xFE10,0x800);c.word(0xFE02,1);c.run(480)
 assert c.byte(0xF600)==12 and c.byte(P+5)==2
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xA300+i,b)
 c.word(0xA3D0,0);c.word(0xA3D2,0);long(P,0xFFFFA300);c.run(2)
 def invoke(label,a0=O,a1=P,d0=0):
  for off in range(0,1024,128):c.word(0xAC00+off,0)
  c.word(0xF590,0)
  regs=[0x11330000+i*0x10101 for i in range(15)];regs[0]=d0;regs[7]=0x13579BDF;regs[8]=0xFFFF0000+a0;regs[9]=0xFFFF0000+a1;regs[13]=address(label)
  for i,v in enumerate(regs):long(0xA400+i*4,v)
  token=(c.word(0xA3D0)+1)&65535;c.word(0xA3D0,token)
  for _ in range(3):
   c.run(1)
   if c.word(0xA3D2)==token:break
  assert c.word(0xA3D2)==token,('Native helper stalled',label)
  out=[ptr(0xA500+i*4)for i in range(15)];assert out[7]==regs[7],('ExecutorD7 clobbered',label)
  return out,c.word(0xA53C)
 for completed,index,seed in itertools.product((27,23,15,30,29),range(5),range(32)):
  for i in range(5):c.byte(0xFFC8+i,6 if completed>>i&1 else 1)
  c.word(0xFFE8,4);c.word(0x9FA4,index);long(0xF636,seed);c.byte(0x9FAD,0)
  invoke('World_AdvanceIndex');chosen=c.word(0x9FA4)
  assert not completed>>chosen&1,('Evening roulette selected finished attraction',completed,index,seed,chosen)
 print('All Evening choices eligible',flush=True)
if __name__=='__main__':
 try:scenario();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
