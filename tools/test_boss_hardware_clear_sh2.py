"""Archived EABA experiment: hidden/front framebuffer, CLUT, page bounds, ABI.

The active source intentionally restored CPU clearing after negative timing.
Controlled CPUs and WDT samples are diagnostic, not NTSC gameplay evidence.
"""
import ctypes as C,hashlib,itertools,json,os,re,struct,subprocess
from pathlib import Path
import test_spring2 as f
from test_cttz_cache_sh2 import chunks,swapped
R=Path(__file__).resolve().parents[1]
def main():
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 def lab(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
 n=f.Native('auto',executor_address=0xa600);c=n.c
 c.dll.retro_serialize_size.restype=C.c_size_t;length=c.dll.retro_serialize_size();buf=C.create_string_buffer(length);assert c.dll.retro_serialize(buf,length)
 initial=bytes(buf.raw);parts=chunks(initial);at,size=parts[36];base=swapped(initial[at:at+size]);bg=lab('BGTexture')&0x3ffff
 program=f''' org $0603F200
 mov.w #$F0,r0
 ldc r0,sr
 mov.l #$FFFFFE92,r0
 mov #$11,r1
 mov.b r1,@r0
 mov.l #$FFFFFE80,r2
 mov.w #$A527,r0
 mov.w r0,@r2
 mov.l #$FFFFFE81,r0
 mov.b @r0,r13
 extu.b r13,r13
 mov #0,r10
 mov #4,r12
 mov.l #$0603F600,r11
Repeat:
 mov.l @r11,r2
 mov.l @(4,r11),r3
 mov.l @(8,r11),r7
 mov.l @(12,r11),r5
 mov.l #${lab('BGTexture'):X},r1
 mov.l @(60,r1),r0
 add r1,r0
 mov.l #$12345678,r4
 jsr @r0
 nop
 mov.l #$12345678,r0
 cmp/eq r0,r4
 bf Bad
 mov.l #$0603FF00,r0
 cmp/eq r0,r15
 bf Bad
 mov.l #$FFFFFE81,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov r0,r1
 sub r13,r0
 extu.b r0,r0
 add r0,r10
 mov r1,r13
 dt r12
 bf Repeat
 mov #1,r1
 bra Save
 nop
Bad:
 mov #-1,r1
Save:
 mov.l #$0603F6E0,r0
 mov.l r1,@r0
 mov.l r10,@(4,r0)
Halt:bra Halt
 nop
 lits
'''
 stem=R/f'TEMPfolder/hardware-clear-unit-{os.getpid()}';stem.with_suffix('.asm').write_text(program)
 result=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(stem.with_suffix('.asm').relative_to(R))+','+str(stem.with_suffix('.bin').relative_to(R))+',,'+str(stem.with_suffix('.lst').relative_to(R))],cwd=R,capture_output=True);assert not result.returncode,result.stdout+result.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<0x300
 text=stem.with_suffix('.lst').read_text();halt=int(re.search(r'^([0-9A-F]+)[^\n]*\bHalt:',text,re.M)[1],16)
 palette=initial[parts[38][0]:sum(parts[38])];regs=initial[parts[32][0]:sum(parts[32])];front=struct.unpack_from('<H',regs,0x4a)[0]&1;hidden=front^1
 pattern=bytes((i%251)+1 for i in range(131072))*2
 boxes=((0,0,4,1),(508,239,4,1),(4,3,60,5),(0,0,64,1),(448,223,64,1),(4,0,508,1),(0,0,512,240),(16,8,284,26),(0,0,308,116),(252,100,260,124))
 modes=((0,0),(0,1),(1,1),(2,0),(2,1),(2,2));results=[]
 for name in ('egg','bbz','ssz','aa','cttz','final','kai'):
  bank_at=f.address('Egg_32XBank'if name=='egg'else'CB_Bank_'+name);used=struct.unpack_from('>I',n.image,bank_at+28)[0];bank=n.image[bank_at:bank_at+used];state_offset=struct.unpack_from('>I',bank,56)[0]
  for (x,y,width,height),(active,mode)in itertools.product(boxes,modes):
   ram=bytearray(base);ram[bg:bg+len(bank)]=bank;ram[0x3f200:0x3f200+len(code)]=code
   struct.pack_into('>4I',ram,0x3f600,0x24000200+y*512+x,height,width,mode)
   ram[0x3f6e0:0x3f6e8]=bytes(8)
   struct.pack_into('>I',ram,bg+state_offset+4,0xdeadbeef)
   struct.pack_into('>I',ram,(lab('BossPipeState')&0x3ffff)+28,active)
   struct.pack_into('>I',ram,lab('AutoClearMode')&0x3ffff,mode)
   state=bytearray(initial);where,size=parts[36];state[where:where+size]=swapped(ram)
   where,size=parts[37];state[where:where+size]=swapped(pattern)
   for kind,pc,sp in ((26,0x0603f200,0x0603ff00),(29,halt,0x0603fb00)):
    where,_=parts[kind];struct.pack_into('<I',state,where+60,sp);struct.pack_into('<I',state,where+64,pc);struct.pack_into('<I',state,where+68,pc);struct.pack_into('<I',state,where+76,0xf0)
   assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),len(state));c.run(12);assert c.dll.retro_serialize(buf,length)
   out=chunks(buf.raw);where,size=out[36];actual=swapped(buf.raw[where:where+size]);done,ticks=struct.unpack_from('>2I',actual,0x3f6e0)
   assert done==1,('Clear failed/ABI',name,x,y,width,height,active,mode,done)
   assert struct.unpack_from('>I',actual,bg+state_offset+4)[0]==0,('Union reset',name)
   where,size=out[37];framebuffer=swapped(buf.raw[where:where+size]);expected=bytearray(pattern)
   for row in range(y,y+height):
    begin=hidden*131072+512+row*512+x;expected[begin:begin+width]=bytes(width)
   assert framebuffer==expected,('Framebuffer clear/page/front mismatch',name,x,y,width,height,active,mode,next((i for i,(a,b)in enumerate(zip(framebuffer,expected))if a!=b),None))
   where,size=out[38];assert buf.raw[where:where+size]==palette,('CLUT changed',name)
   where,size=out[32];after_regs=buf.raw[where:where+size];hardware=active==2 and mode==1 and width>=64
   if hardware:assert struct.unpack_from('<H',after_regs,0x44)[0]&255==width//2-1,('Hardware path absent',name,width,after_regs[0x44:0x46].hex())
   else:assert after_regs[0x44:0x4a]==regs[0x44:0x4a],('Unowned/short clear touched fill registers',name,active,mode,width)
   assert struct.unpack_from('<H',after_regs,0x4a)[0]&3==front,'FS changed or FEN still busy'
   results.append(dict(bank=name,box=[x,y,width,height],active=active,auto_mode=mode,hardware=hardware,repetitions=4,wdt_ticks=ticks))
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),cases=len(results),full_framebuffer_bytes_checked=len(results)*len(pattern),all7_resident_headers=True,hidden_only_exact_page_bounds=True,physical_CLUT_unchanged=True,PR_stack_R4_preserved=True,active0_active1_and_invalid_auto_fallback=True,wdt_tick_ms=8192/23000000*1000,diagnostic_timings=results,performance_acceptance=False)
 (R/'32x/generated/test-boss-hardware-clear-sh2.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items()if k!='diagnostic_timings'}))
if __name__=='__main__':main()
