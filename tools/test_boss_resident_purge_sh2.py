"""Execute the compiled resident-source predicate with marked outgoing edges.

Only the two outgoing edges are replaced by return markers. The actual gate
instructions and bounds reads execute unchanged. This proves branch selection,
not cache hardware emulation; bank-transition/pixel proofs remain separate.
"""
import ctypes as C,hashlib,itertools,json,os,re,struct,subprocess
from pathlib import Path
import test_spring2 as f
from test_cttz_cache_sh2 import chunks,swapped
R=Path(__file__).resolve().parents[1]

def lab(text,name):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',text,re.M)[1],16)

def main():
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes()
 shared=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 symbols=Path(str(Path(os.environ['ENGINE_TEST_ROM']).with_suffix(''))+'-symbols')
 report=json.loads((symbols/'boss-cttz-render-source.json').read_text())
 private=(symbols/'boss-cttz-kernel-1.lst').read_text()
 bg=lab(shared,'BGTexture');bank_at=f.address('CB_Bank_cttz')
 used=struct.unpack_from('>I',image,bank_at+28)[0]
 bank=bytearray(image[bank_at:bank_at+used]);kernel=report['kernel_offsets'][1]
 first=struct.unpack_from('>I',bank,32)[0]
 assert first==report['kernel_offsets'][0]
 entry=bg+kernel+lab(private,'BossParallelDraw')
 purge=kernel+lab(private,'BossParallelPurge');resident=kernel+lab(private,'BossParallelResident')
 original=bytes(bank)
 # Preserve the actual branch destinations, changing only their effects.
 assert resident==purge+6
 assert bank[purge+2:purge+6]==bytes.fromhex('e2112020')
 bank[purge:purge+6]=bytes.fromhex('e001000b0009')
 bank[resident:resident+6]=bytes.fromhex('e000000b0009')
 n=f.Native('auto',executor_address=0xa600);c=n.c
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 assert c.dll.retro_serialize(buf,size);initial=bytes(buf.raw);parts=chunks(initial)
 off,amount=parts[36];base=swapped(initial[off:off+amount]);prefix=lab(shared,'StageMaskSpace')
 mailbox=prefix+0x4800
 checks=''.join(f' mov r{i},r0\n cmp/eq #57,r0\n bf Fail\n'for i in(5,8,9,10,11,12,13,14))
 program=f''' org $0603F200
 mov.w #$F0,r0
 ldc r0,sr
 mov.l #${prefix:X},r6
Loop:
 mov.l @r6+,r0
 tst r0,r0
 bt Done
 mov.l #${mailbox+0x20000000:X},r1
 mov.l r0,@(20,r1)
 mov.l @r6+,r0
 mov.l r0,@(48,r1)
 mov.l @r6+,r2
 mov.l @r6+,r0
 mov.l #$2603F6E4,r3
 mov.l r0,@r3
 mov r6,r0
 mov.l r0,@(4,r3)
 mov #57,r5
 mov r5,r8
 mov r5,r9
 mov r5,r10
 mov r5,r11
 mov r5,r12
 mov r5,r13
 mov r5,r14
 mov #67,r0
 lds r0,macl
 mov.l #${entry:X},r7
 jsr @r7
 nop
AfterGate:
 mov.l #$2603F6E4,r3
 mov.l @r3,r4
 cmp/eq r4,r0
 bf Fail
 mov.l @(4,r3),r0
 cmp/eq r6,r0
 bf Fail
 mov.l #${mailbox+0x20000000:X},r0
 cmp/eq r1,r0
 bf Fail
 mov.l #${entry:X},r0
 cmp/eq r7,r0
 bf Fail
 sts macl,r0
 cmp/eq #67,r0
 bf Fail
{checks}
 sts pr,r0
 mov.l #AfterGate,r3
 cmp/eq r3,r0
 bf Fail
 bra Loop
 nop
Done: mov #1,r0
 bra Store
 nop
Fail: mov #-1,r0
Store: mov.l #$2603F6E0,r3
 mov.l r0,@r3
Halt:bra Halt
 nop
 lits
'''
 stem=R/f'TEMPfolder/purge-gate-{os.getpid()}'
 stem.with_suffix('.asm').write_text(program)
 p=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(stem.with_suffix('.asm').relative_to(R))+','+str(stem.with_suffix('.bin').relative_to(R))+',,'+str(stem.with_suffix('.lst').relative_to(R))],cwd=R,capture_output=True)
 assert not p.returncode,p.stdout+p.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<0x400
 halt=lab(stem.with_suffix('.lst').read_text(),'Halt')
 positions=[prefix,prefix+5632-4,prefix+22016-4,bg-4,bg,bg+4,bg+first-4,bg+first,bg+first+4,bg+used-4,bg+used,bg+72768-4,bg+72768]
 cases=[];expected_counts=[0,0]
 for state,source,alias,basealias in itertools.product((-1,-2,-2147483648,1,3,127),positions,(0,0x20000000,0x80000000,0xa0000000),(0,0x20000000)):
  expected=int(not(state<0 and bg<=source<bg+first))
  cases.append(struct.pack('>4I',state&0xffffffff,source|alias,bg|basealias,expected));expected_counts[expected]+=1
 total=0
 for begin in range(0,len(cases),96):
  commands=b''.join(cases[begin:begin+96])+bytes(4)
  ram=bytearray(base);ram[bg&0x3ffff:(bg&0x3ffff)+len(bank)]=bank
  ram[prefix&0x3ffff:(prefix&0x3ffff)+len(commands)]=commands
  ram[0x3f200:0x3f200+len(code)]=code;ram[0x3f6e0:0x3f6ec]=bytes(12)
  state=bytearray(initial);state[off:off+amount]=swapped(ram)
  for kind,pc,sp in((26,0x0603f200,0x0603ff00),(29,halt,0x0603fb00)):
   at,_=parts[kind];struct.pack_into('<I',state,at+60,sp);struct.pack_into('<I',state,at+64,pc);struct.pack_into('<I',state,at+68,pc);struct.pack_into('<I',state,at+76,0xf0)
  assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),len(state));c.run(4)
  assert c.dll.retro_serialize(buf,size);at,length=chunks(buf.raw)[36];actual=swapped(buf.raw[at:at+length])
  assert struct.unpack_from('>I',actual,0x3f6e0)[0]==1,('Actual gate mismatch',begin)
  assert actual[bg&0x3ffff:(bg&0x3ffff)+len(bank)]==bank,'Gate wrote resident code/data'
  total+=len(cases[begin:begin+96])
 proof=dict(passed=True,rom_sha256=hashlib.sha256(image).hexdigest(),actual_SH2_cases=total,
            resident_skip_cases=expected_counts[0],required_purge_cases=expected_counts[1],
            first_kernel_bound=first,private_mutable_and_tail_excluded=True,
            alias_sign_bits=True,geometry_forced_purge=True,PR_MACL_preserved=True,
            no_resident_writes=True,limitations='Marked branch edges; actual cache-staleness behavior and full drawing are separate proofs.')
 (R/'32x/generated/test-boss-resident-purge-sh2.json').write_text(json.dumps(proof,indent=2));print(json.dumps(proof),flush=True)
if __name__=='__main__':main()
