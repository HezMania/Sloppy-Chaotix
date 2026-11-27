"""Actual compiled VBlank/HBlank bank and exception-frame preservation.

Stationary CPU correctness only. Test ROM hooks change the selector inside each
handler; no shipping code, accepted timing workload or thresholds are changed.
"""
import hashlib,itertools,json,os,re,struct,subprocess
from pathlib import Path
import test_spring2 as f
import test_32x_sonic as m
R=Path(__file__).resolve().parents[1]

def main():
 rom=Path(os.environ['ENGINE_TEST_ROM']);image=bytearray(rom.read_bytes());original_sha=hashlib.sha256(image).hexdigest()
 addr=m.address
 assert 0x880000<=addr('VBlank')<0x900000,'Requires the fixed-window RV0 architecture'
 entry=m.diagnostic_rom_address(offset=0x800,size=0x400)
 assert m.rom_bytes(image,entry,0x400)==b'\xff'*0x400,'Diagnostic reservation is occupied'
 v=addr('VBlank');h=addr('HBlank')
 # Entry stack order is source-owned bank word, then old register frame.
 assert m.rom_bytes(image,v,6)==bytes.fromhex('3f3900a15104')
 assert m.rom_bytes(image,h,10)==bytes.fromhex('46fc27003f3900a15104')
 assert m.rom_bytes(image,v+6,4)==bytes.fromhex('48e7fffe')
 vp=v+10;begin=addr('CBMD_VBlankBegin')
 assert m.rom_bytes(image,vp,6)==struct.pack('>HI',0x4eb9,begin)
 hp=h+10;stolen=m.rom_bytes(image,hp,6)
 assert stolen[:2]==bytes.fromhex('4a78') and stolen[4]==0x67 and stolen[5],stolen.hex()
 pal=int.from_bytes(stolen[2:4],'big');disp=stolen[5]-(256 if stolen[5]&128 else 0);nochange=hp+6+disp
 fields=dict(bank=0xFFFFA700,other=0xFFFFA702,sr=0xFFFFA704,out_sr=0xFFFFA706,before=0xFFFFA708,after=0xFFFFA70C,out_bank=0xFFFFA710,regs=0xFFFFA720)
 source=f""" org ${entry:X}
RunVBlank:
 move.w ($FFFFA700).l,($A15104).l
 move.l sp,($FFFFA708).l
 pea Returned(pc)
 move.w ($FFFFA704).l,-(sp)
 movem.l ($FFFFA400).w,d0-d7/a0-a6
 jmp (${v:X}).l
RunHBlank:
 move.w ($FFFFA700).l,($A15104).l
 move.l sp,($FFFFA708).l
 pea Returned(pc)
 move.w ($FFFFA704).l,-(sp)
 movem.l ($FFFFA400).w,d0-d7/a0-a6
 jmp (${h:X}).l
Returned:
 movem.l d0-d7/a0-a6,($FFFFA720).l
 move.w sr,($FFFFA706).l
 move.l sp,($FFFFA70C).l
 move.w ($A15104).l,($FFFFA710).l
 rts
VBlankBankHook:
 move.w ($FFFFA702).l,($A15104).l
 jmp (${begin:X}).l
HBlankBankHook:
 move.w ($FFFFA702).l,($A15104).l
 tst.w (${0xFFFF0000|pal:X}).l
 bne.s HContinue
 jmp (${nochange:X}).l
HContinue:
 jmp (${hp+6:X}).l
"""
 stem=R/f'TEMPfolder/rv0-irq-bank-{os.getpid()}';stem.with_suffix('.asm').write_text(source)
 r=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',f'{stem.with_suffix(".asm")},{stem.with_suffix(".bin")},,{stem.with_suffix(".lst")}'],capture_output=True)
 assert not r.returncode,r.stdout+r.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<0x400
 listing=stem.with_suffix('.lst').read_text()
 def label(n):return int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+n+':',listing,re.M)[1],16)
 m.patch_rom(image,entry,code);m.pack_rom('>HI',image,vp,0x4eb9,label('VBlankBankHook'));m.pack_rom('>HI',image,hp,0x4ef9,label('HBlankBankHook'))
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 patched=stem.with_suffix('.32x');patched.write_bytes(image);os.environ['ENGINE_TEST_ROM']=str(patched);os.environ['SPRING_TEST_ROM']=str(patched)
 n=f.Native('auto',executor_address=0xA600);c=n.c;cases=[]
 for kind,bank,sr in itertools.product(('vblank','hblank-empty','hblank-palette','hblank-late'),range(4),(0x2700,0x271F,0x2605,0x230A)):
  target=label('RunVBlank'if kind=='vblank'else'RunHBlank')
  before=[(0x13570000+i*0x10101)&0xffffffff for i in range(15)];before[13]=target
  for i,value in enumerate(before):n.long(0xA400+4*i,value)
  c.word(0xA700,bank);c.word(0xA702,(bank+1)&3);c.word(0xA704,sr)
  c.word(0xF644,1 if kind in('hblank-palette','hblank-late')else 0)
  c.byte(0xF64F,1 if kind=='hblank-late'else 0);c.byte(0xF62A,0)
  c.word(0xFC00,0x5A5A);c.word(0xFC02,0xA5A5)
  token=(c.word(0xA3D0)+1)&65535;c.word(0xA3D0,token)
  for _ in range(4):
   c.run(1)
   if c.word(0xA3D2)==token:break
  if c.word(0xA3D2)!=token:
   import ctypes as C
   c.dll.retro_serialize_size.restype=C.c_size_t
   amount=c.dll.retro_serialize_size();dump=C.create_string_buffer(amount)
   assert c.dll.retro_serialize(dump,amount)
   (R/'TEMPfolder/rv0-irq-failure.state').write_bytes(dump.raw)
   raise AssertionError(('IRQ return stalled',kind,bank,sr))
  actual=[n.readlong(0xA720+4*i)for i in range(15)]
  assert actual==before,('GPRs',kind,bank,sr,actual,before)
  assert c.word(0xA706)==sr,('Saved exception SR',kind,bank,hex(c.word(0xA706)),hex(sr))
  assert n.readlong(0xA708)==n.readlong(0xA70C),('Exception stack imbalance',kind,bank)
  assert c.word(0xA710)==bank,('Far bank not restored',kind,bank,c.word(0xA710))
  assert(c.word(0xFC00),c.word(0xFC02))==(0x5A5A,0xA5A5),'Stack reached existing error-register buffer'
  cases.append(dict(handler=kind,bank=bank,SR=sr))
 report=dict(passed=True,rom_sha256=original_sha,actual_68000_cases=len(cases),all_GPR_SR_SP=True,all_four_banks=True,body_selector_changed=True,stack_canary_FC00=True,scope='Actual compiled IRQ paths with synthetic exception frames; no NTSC or real-hardware claim.')
 (R/'32x/generated/test-rv0-irq-bank.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))
if __name__=='__main__':main()

