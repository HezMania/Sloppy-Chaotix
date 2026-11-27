"""Original-ROM vs exact zero-bit-pair skip, actual 68000 mailbox only."""
import hashlib,json,math,os,random,struct,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 raw=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();base=0x95a00
 assert raw[base:base+128]==b'\xff'*128
 integrated=os.environ.get('BOSS_SQRT_INTEGRATED')=='1'
 old=f.address('CB_CalcSqrtOriginal'if integrated else'CB_CalcSqrt');loop=f.address('CB_loc_8F5ADA')
 assert raw[old:old+8]==bytes.fromhex('220074007600780f')
 stem=R/f'TEMPfolder/sqrt-proof-{os.getpid()}'
 stem.with_suffix('.asm').write_text(f'CB_loc_8F5ADA equ ${loop:X}\n org ${base:X}\n'+(R/'32x/boss-sqrt68k.asm').read_text())
 def assemble(p):
  q=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(p.with_suffix('.asm'))+','+str(p.with_suffix('.bin'))],capture_output=True);assert not q.returncode,q.stdout+q.stderr;return p.with_suffix('.bin').read_bytes()
 blob=assemble(stem);fast=f.address('CB_CalcSqrt')if integrated else base
 if integrated:assert raw[fast:fast+len(blob)]==blob, 'Integrated helper differs from proved overlay'
 image=bytearray(raw);image[base:base+len(blob)]=blob;struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 # Patch only a diagnostic cartridge copy; the mailbox holds gameplay.
 overlay=stem.with_suffix('.32x');overlay.write_bytes(image);os.environ['SPRING_TEST_ROM']=str(overlay)
 n=f.Native('auto',executor_address=0xa600);c=n.c
 wrapper=stem.with_name(stem.name+'-wrapper')
 wrapper.with_suffix('.asm').write_text(f''' org $FFFFA680
 tst.w ($FFFFB906).l
 bne.s Fast
 move.l ($FFFFB900).l,d0
 move.w ($FFFFB904).l,ccr
 jmp (${old:X}).l
Fast:
 move.l ($FFFFB900).l,d0
 move.w ($FFFFB904).l,ccr
 jmp (${fast:X}).l
''')
 for i,v in enumerate(assemble(wrapper)):c.byte(0xa680+i,v)
 lookup=f.address;f.address=lambda k:0xffffa680 if k=='SqrtCase'else lookup(k)
 cases=0
 def case(value,ccr):
  nonlocal cases
  n.long(0xb900,value);c.word(0xb904,ccr);out=[]
  for mode in(0,1):
   c.word(0xb906,mode);regs=n.call('SqrtCase');out.append((regs,n.sr&31))
  assert out[0]==out[1],(hex(value),ccr,out)
  root=math.isqrt(value);assert out[1][0][:5]==[(value&0xffff0000)|root,0,root*2,value-root*root,65535],(value,out)
  cases+=1
  if cases%8192==0:print('sqrt cases',cases,flush=True)
 for value in range(65536):case(value,value&31)
 values={0,1,2,3,0xffff,0x10000,0x10001,0xffffff,0x1000000,0x1000001,0x3fffffff,0x40000000,0x7fffffff,0x80000000,0xffffffff}
 for root in list(range(512))+list(range(65024,65536))+list(range(0,65536,17)):
  for d in(-1,0,1):
   v=root*root+d
   if 0<=v<=0xffffffff:values.add(v)
 rng=random.Random(0x53515254)
 values.update(rng.getrandbits(32)for _ in range(8192))
 for value in sorted(values):case(value,value&31)
 for value in(0,1,65535,65536,0xffffff,0x1000000,0x40000000,0xffffffff):
  for ccr in range(32):case(value,ccr)
 report=dict(passed=True,rom_sha256=hashlib.sha256(raw).hexdigest(),helper_sha256=hashlib.sha256(blob).hexdigest(),helper_bytes=len(blob),actual68000_cases=cases,exhaustive_16bit=True,all15_GPR_and_CCR=True,original_D0_high16=True,independent_math_outputs=True,integrated_production_entry=integrated,NTSC_not_established=True)
 (R/'32x/generated/test-boss-sqrt.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)



