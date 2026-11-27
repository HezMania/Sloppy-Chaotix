"""Isolated Master-only row-copy benchmark; no gameplay or hardware speed claim.

Other SH2 is parked with SR=F0. Uses the immutable CTTZ CPU copy16 loop,
changing only its row-end to RTS in the test state. DMA1 is auto-request,
dual-address16-bit cycle-steal/burst, polled to TE before the next row.
"""
import ctypes as C,hashlib,itertools,json,os,re,struct,subprocess
from pathlib import Path
import test_spring2 as f
from test_cttz_cache_sh2 import chunks,swapped
R=Path(__file__).resolve().parents[1]
def label(s,n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',s,re.M)[1],16)

def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c
 shared=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 symbols=Path(str(Path(os.environ['ENGINE_TEST_ROM']).with_suffix(''))+'-symbols')
 asset=json.loads((symbols/'boss-cttz-render-source.json').read_text())
 local=(symbols/'boss-cttz-kernel-1.lst').read_text();bg=label(shared,'BGTexture')
 bank_at=f.address('CB_Bank_cttz');used=struct.unpack_from('>I',n.image,bank_at+28)[0]
 bank=bytearray(n.image[bank_at:bank_at+used]);k=asset['kernel_offsets'][1]
 cpu=bg+k+label(local,'EggScaledBlitAlign')
 end=k+label(local,'EggScaledNextRow');bank[end:end+4]=bytes.fromhex('000b0009')
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 assert c.dll.retro_serialize(buf,size);initial=bytes(buf.raw);parts=chunks(initial)
 pos,amount=parts[36];base=swapped(initial[pos:pos+amount]);prefix=label(shared,'StageMaskSpace')
 program=f''' org $0603F200
 mov.w #$F0,r0
 ldc r0,sr
 mov.l #$2603F640,r3
 stc sr,r0
 mov.l r0,@(16,r3)
 mov r0,r13
 mov.l #$FFFFFE92,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l r0,@(8,r3)
 or #16,r0
 mov.b r0,@r1
 mov.l #$FFFFFF80,r1
 mov #4,r2
 add #24,r3
SaveDMA0:
 mov.l @r1+,r0
 mov.l r0,@r3
 add #4,r3
 dt r2
 bf SaveDMA0
 mov.l #$FFFFFF8C,r1
 mov.l @r1,r0
 tst #1,r0
 bf Failed
 mov.l #$FFFFFFB0,r1
 mov.l @r1,r0
 mov.l #$2603F640,r3
 mov.l r0,@(60,r3)
 mov #1,r0
 mov.l r0,@r1
 mov.l #$FFFFFF90,r8
 mov #0,r0
 mov.l r0,@(12,r8)
 mov.l #$2603F600,r14
 mov.l @(12,r14),r7
 mov.l @(16,r14),r12
 mov #0,r9
 mov #0,r10
 mov.l #$FFFFFE80,r1
 mov.w #$A507,r0
 mov.w r0,@r1
 mov.w #$5A00,r0
 mov.w r0,@r1
 mov.w #$A527,r0
 mov.w r0,@r1
NextRow:
 mov r9,r0
 shll8 r0
 mov.l @r14,r11
 add r0,r11
 shll r0
 mov.l @(4,r14),r1
 add r0,r1
 mov.l @(8,r14),r2
 tst r7,r7
 bf DMA
 mov.l #${cpu:X},r0
 jsr @r0
 nop
 bra RowDone
 nop
DMA:
 mov #0,r0
 mov.l r0,@(12,r8)
 mov.l r11,@r8
 mov.l r1,@(4,r8)
 mov r2,r0
 shlr r0
 mov.l r0,@(8,r8)
 mov.w #$5601,r0
 mov #2,r3
 cmp/eq r3,r7
 bf DMAStart
 mov.w #$5611,r0
DMAStart:
 mov.l r0,@(12,r8)
DMAWait:
 add #1,r10
 mov.l @(12,r8),r0
 tst #2,r0
 bt DMAWait
 mov #0,r0
 mov.l r0,@(12,r8)
RowDone:
 add #1,r9
 mov r9,r0
 and #63,r0
 mov r0,r9
 dt r12
 bf NextRow
 mov.l #$24000200,r0
 mov.l @r0,r0
 mov.l #$FFFFFE81,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l #$2603F640,r3
 mov.l r0,@(4,r3)
 mov.l r10,@(56,r3)
 mov.l #$FFFFFE80,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov r3,r2
 add #68,r2
 mov.l r0,@r2
 mov.w #$A507,r0
 mov.w r0,@r1
 mov.l #$FFFFFFB0,r1
 mov.l @(60,r3),r0
 mov.l r0,@r1
 mov.l @r1,r0
 mov r3,r2
 add #64,r2
 mov.l r0,@r2
 mov.l #$FFFFFE92,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l r0,@(12,r3)
 mov.l #$FFFFFF80,r1
 mov #4,r2
 add #40,r3
CheckDMA0:
 mov.l @r1+,r0
 mov.l r0,@r3
 add #4,r3
 dt r2
 bf CheckDMA0
 ldc r13,sr
 mov.l #$2603F640,r3
 stc sr,r0
 mov.l r0,@(20,r3)
 mov #1,r0
 mov.l r0,@r3
 bra Halt
 nop
Failed:
 mov.l #$2603F640,r3
 mov #-1,r0
 mov.l r0,@r3
Halt:bra Halt
 nop
 lits
'''
 stem=R/f'TEMPfolder/dma1-rows-{os.getpid()}';stem.with_suffix('.asm').write_text(program)
 p=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(stem.with_suffix('.asm').relative_to(R))+','+str(stem.with_suffix('.bin').relative_to(R))+',,'+str(stem.with_suffix('.lst').relative_to(R))],cwd=R,capture_output=True)
 assert not p.returncode,p.stdout+p.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<0x400
 halt=label(stem.with_suffix('.lst').read_text(),'Halt')
 regs=initial[parts[32][0]:sum(parts[32])];front=struct.unpack_from('<H',regs,0x4a)[0]&1;hidden=front^1
 pattern=bytearray(b'\x5a'*262144)
 for b in(0,131072):
  for y in range(256):struct.pack_into('>H',pattern,b+y*2,(512+min(y,223)*512)//2)
 palette=initial[parts[38][0]:sum(parts[38])]
 results=[];unsupported=[]
 for length,sa,da,kind in itertools.product((32,64,134,252),(0,2),(0,2),('mixed','zero')):
  source=bytes(0 if kind=='zero'or (i%256)%3==0 else(i*7+i//256*13)%251+1 for i in range(16384))
  for mode in(0,1,2):
   if mode in unsupported:continue
   ram=bytearray(base);ram[bg&0x3ffff:(bg&0x3ffff)+len(bank)]=bank
   origin=(prefix&0x3ffff)+0x200;ram[origin:origin+len(source)]=source
   ram[0x3f200:0x3f200+len(code)]=code
   struct.pack_into('>5I',ram,0x3f600,0x06000000+origin+sa,0x24020200+64*512+da,length,mode,512)
   ram[0x3f640:0x3f690]=bytes(80)
   state=bytearray(initial);at,nbytes=parts[36];state[at:at+nbytes]=swapped(ram)
   at,nbytes=parts[37];state[at:at+nbytes]=swapped(pattern)
   for chunk,pc,sp in((26,0x0603f200,0x0603ff00),(29,halt,0x0603fb00)):
    at,_=parts[chunk];struct.pack_into('<I',state,at+60,sp);struct.pack_into('<I',state,at+64,pc);struct.pack_into('<I',state,at+68,pc);struct.pack_into('<I',state,at+76,0xf0)
   assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),len(state));c.run(12)
   assert c.dll.retro_serialize(buf,size);out=chunks(buf.raw);at,nbytes=out[36];actual=swapped(buf.raw[at:at+nbytes])
   values=struct.unpack_from('>18I',actual,0x3f640);done,ticks=values[:2]
   if not done and mode:
    unsupported.append(mode);results.append(dict(mode=mode,completed=False,scope='Auto-request DMA1 did not finish in this PicoDrive fixture'));continue
   assert done==1,('Benchmark failed',length,sa,da,kind,mode,done)
   assert not values[17]&128,('WDT elapsed exceeded one wrap',values[17])
   assert values[2]==values[3]and values[4]==values[5],('CCR/SR changed',values[2:6])
   assert values[6:10]==values[10:14],('DMA0 registers changed',values[6:14])
   assert values[15]==values[16],('DMAOR not restored',values[15:17])
   at,nbytes=out[37];fb=swapped(buf.raw[at:at+nbytes]);expected=bytearray(pattern)
   for y in range(64):
    for x,value in enumerate(source[y*256+sa:y*256+sa+length]):
     if value:expected[hidden*131072+512+(64+y)*512+da+x]=value
   assert fb==expected,('Full framebuffer/alpha/canary mismatch',length,sa,da,kind,mode)
   at,nbytes=out[38];assert buf.raw[at:at+nbytes]==palette,'CLUT changed'
   assert actual[origin:origin+len(source)]==source,'DMA source modified before reuse'
   results.append(dict(length=length,source_alignment=sa,destination_alignment=da,pattern=kind,mode=mode,completed=True,rows=512,ticks=ticks,milliseconds=ticks*8192/23000000*1000,polls=values[14],full_framebuffer_canaries=True,DMA0_CCR_SR_preserved=True))
 proof=dict(rom_sha256=hashlib.sha256(n.image).hexdigest(),diagnostic_only=True,performance_acceptance=False,
            results=results,unsupported_modes=unsupported,
            limitations='PicoDrive only; isolated idle peer and repeated64-row source working set. No simultaneous DMA0, gameplay timing, or hardware throughput proof.')
 (R/'32x/generated/bench-boss-dma1-rows.json').write_text(json.dumps(proof,indent=2));print(json.dumps(proof),flush=True)
if __name__=='__main__':main()
