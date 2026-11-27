"""Actual bank transition from64 stale entries into bank13, before its first draw."""
import ctypes as C,json,os,re,struct,subprocess
from pathlib import Path
import test_spring2 as f
from test_cttz_cache_sh2 import chunks,swapped
R=Path(__file__).resolve().parents[1]
def main():
 text=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 def lab(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',text,re.M)[1],16)
 n=f.Native('auto',executor_address=0xa600);c=n.c;c.dll.retro_serialize_size.restype=C.c_size_t;length=c.dll.retro_serialize_size();buf=C.create_string_buffer(length);assert c.dll.retro_serialize(buf,length)
 original=bytes(buf.raw);parts=chunks(original);at,sz=parts[36];ram=bytearray(swapped(original[at:at+sz]))
 code=f''' org $0603F200
 mov.w #$F0,r0
 ldc r0,sr
 mov.l #$FFFFFE92,r0
 mov #$11,r1
 mov.b r1,@r0
 mov.l #${lab('CTTZResidentSource'):X},r0
 mov.l #${0x02000000+f.address('CB_Bank_cttz'):X},r1
 mov.l r1,@r0
 mov.l #${lab('ObjectArtBank'):X},r0
 mov #2,r1
 mov.l r1,@r0
 mov.l #${lab('StageFrame'):X},r0
 mov.l #$0D000000,r1
 mov.l r1,@r0
 mov.l #${lab('SSZCachedCount'):X},r0
 mov #64,r1
 mov.l r1,@r0
 mov.l #${lab('SSZCacheFirstEnd'):X},r0
 mov.w #22528,r1
 mov.l r1,@r0
 mov.l #${lab('SwitchObjectBank'):X},r0
 jsr @r0
 nop
 mov.l #${lab('SSZCachedCount'):X},r0
 mov.l @r0,r1
 mov.l #$0603F6D0,r0
 mov.l r1,@r0
 mov.l #${lab('BGTexture'):X},r1
 mov.l @(28,r1),r1
 mov.l r1,@(4,r0)
 mov #1,r3
 mov #4,r4
 mov.l #$0603F600,r9
 mov.l #${lab('SSZDecodePose'):X},r0
 jsr @r0
 nop
 mov.l #${lab('SSZCacheFirstEnd'):X},r0
 mov.l @r0,r1
 mov.l #$0603F6D0,r0
 mov.l r1,@(8,r0)
 mov #1,r1
 mov.l r1,@(12,r0)
Halt:bra Halt
 nop
 lits
'''
 stem=R/f'TEMPfolder/cache-bank-reset-{os.getpid()}';stem.with_suffix('.asm').write_text(code)
 result=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(stem.with_suffix('.asm').relative_to(R))+','+str(stem.with_suffix('.bin').relative_to(R))+',,'+str(stem.with_suffix('.lst').relative_to(R))],cwd=R,capture_output=True);assert not result.returncode,result.stdout+result.stderr
 body=stem.with_suffix('.bin').read_bytes();assert len(body)<0x300
 listing=stem.with_suffix('.lst').read_text();halt=int(re.search(r'^([0-9A-F]+)[^\n]*\bHalt:',listing,re.M)[1],16)
 ram[0x3f200:0x3f200+len(body)]=body;ram[0x3f600:0x3f603]=bytes((0,3,37));ram[0x3f6d0:0x3f6e0]=bytes(16)
 state=bytearray(original);state[at:at+sz]=swapped(ram)
 for kind,pc,sp in ((26,0x0603f200,0x0603ff00),(29,halt,0x0603fb00)):
  where,_=parts[kind];struct.pack_into('<I',state,where+60,sp);struct.pack_into('<I',state,where+64,pc);struct.pack_into('<I',state,where+68,pc);struct.pack_into('<I',state,where+76,0xf0)
 assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),len(state));c.run(8);assert c.dll.retro_serialize(buf,length)
 at,sz=chunks(buf.raw)[36];actual=swapped(buf.raw[at:at+sz]);count,used,firstend,done=struct.unpack_from('>4I',actual,0x3f6d0)
 assert done==1,('Transition did not return',count,used,firstend,done)
 assert count==0,('Bank13 inherited ordinary64 entries',count)
 assert used==72680,('Wrong resident bank copied',used)
 # Best fit places this four-byte pose in the smaller resident-tail hole.
 assert firstend==0,('Empty first span inherited a stale extent',firstend)
 where,_=chunks(buf.raw)[26];pointer=struct.unpack_from('<I',buf.raw,where+9*4)[0]
 assert pointer==lab('BGTexture')+used,('Best-fit tail address',hex(pointer))
 assert actual[pointer&0x3ffff:(pointer&0x3ffff)+4]==bytes([37])*4
 print(json.dumps(dict(passed=True,actual_bank_transition=True,old_count=64,new_count_before_decode=count,first_end_after_first_decode=firstend,packed_used=used)))
if __name__=='__main__':main()
