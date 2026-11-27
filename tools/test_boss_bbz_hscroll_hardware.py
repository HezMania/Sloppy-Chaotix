"""Actual VDP retention across ordered full/omitted H-scroll streams.

Diagnostic mailbox/serialization correctness only, never speed acceptance.
CPU key generation and lifecycle seal publication are tested independently.
"""
import ctypes as C, hashlib, json, os, struct, subprocess, sys, traceback
from pathlib import Path
import test_spring2 as f
from test_boss_md_capture import chunks
R=Path(__file__).resolve().parents[1]

def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c
 c.dll.retro_serialize_size.restype=C.c_size_t
 size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def hardware():
  assert c.dll.retro_serialize(buf,size)
  parts=chunks(bytes(buf.raw))
  return tuple(parts[k] for k in (3,5,6))+(parts[8][:32],)
 def memory(a,count):return bytes(c.byte(a+i)for i in range(count))
 def write(a,data):
  for i,b in enumerate(data):c.byte(a+i,b)
 def context(epoch=1,pause=0,debug=0):
  c.byte(0xff8d,2);c.byte(f.address('v_act')&65535,4)
  c.word(0xf5aa,0x4250);c.word(0x7b82,2);c.word(0x7b84,epoch)
  c.word(0x7bda,1);c.byte(0x7d79,1);c.byte(0x7d78,1)
  c.word(f.address('f_pause')&65535,pause);c.word(0xfe08,debug)
 def capture(slot):
  before=hardware();n.call('BP_MD_Begin',a0=slot)
  n.call('CBMD_HScroll');n.call('BP_MD_End')
  assert hardware()==before,'Capture changed physical VDP before replay'
  assert c.word(0x7d18)==0,'Capture overflow'
  return c.word(slot+12)
 # Enter the real seal tail with the exact stack shape of MainCapture.
 stem=R/f'TEMPfolder/bbz-scroll-seal-{os.getpid()}'
 stem.with_suffix('.asm').write_text(f' org $FFFFA700\n movem.l d0-a6,-(sp)\n jmp (${f.address("CBMD_MainSeal"):X}).l\n')
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
 assert not p.returncode,p.stdout+p.stderr
 write(0xa700,stem.with_suffix('.bin').read_bytes())
 lookup=f.address
 f.address=lambda name:0xffffa700 if name=='ProofMainSeal'else lookup(name)
 cases=[]
 for index,(x,y,epoch)in enumerate(((0,0,1),(48,0x160,1),(0xe00,0x3b0,1),(0xffff,0x430,2),(0x8000,0xffff,0xffff))):
  context(epoch)
  c.word(f.address('v_screenposx')&65535,x);c.word(f.address('v_screenposy')&65535,y)
  c.word(f.address('v_scrshifty')&65535,0x100)
  c.word(0x7d56,0);c.word(0x7d5e,0)
  n.call('BBZ_Deform');key=memory(0x7d50,8)
  assert key[-2:]==bytes.fromhex('4248'),key.hex()
  full=capture(0x3c00);assert full>=0x400+896
  fullprefix=memory(0x3c00,0x40);fullstream=memory(0x4000,full-0x400)
  # Model an already successfully sealed predecessor that has NOT physically
  # latched yet. Its immutable stream is the only owner of the changed bytes.
  write(0x7d58,key);before=hardware()
  hit=capture(0x4e00);assert hit==0x400,('Hit failed to omit table',hit)
  assert hardware()==before and memory(0x4000,len(fullstream))==fullstream
  assert memory(0x3c00,0x40)==fullprefix,'Later capture overwrote predecessor prefix'
  n.call('BP_MD_Replay',a0=0x3c00);expected=hardware()
  n.call('BP_MD_Replay',a0=0x4e00)
  assert hardware()==expected,'Omitted successor changed retained physical table'
  # Compare a forced complete upload of exactly the same table against hit.
  c.word(0x7d5e,0);forced=capture(0x4e00);assert forced==full
  n.call('BP_MD_Replay',a0=0x4e00)
  assert hardware()==expected,'Forced full upload differs from retained hardware'
  # A changed epoch or scope cannot reuse a previously sealed key.
  misses=[]
  for kind in ('epoch','debug','pause'):
   context(epoch+1 if kind=='epoch'else epoch,pause=int(kind=='pause'),debug=int(kind=='debug'))
   write(0x7d58,key)
   used=capture(0x4e00)
   assert used==full,(kind,used,full)
   misses.append((kind,used))
  cases.append(dict(x=x,y=y,epoch=epoch,full=full,hit=hit,scope=misses))
 seal_cases=[]
 for error in (0,1,2):
  context(7);c.word(0x7d56,0);c.word(0x7d5e,0)
  n.call('BBZ_Deform');key=memory(0x7d50,8)
  n.call('BP_MD_Begin',a0=0x3c00);n.call('CBMD_HScroll')
  c.word(0x3c00,0);n.long(0x7b8e,0xffff3c00)
  c.word(0x7d18,error);before=hardware();old_sealed=memory(0x7d58,8)
  n.call('ProofMainSeal')
  assert hardware()==before,'Seal performed physical VDP writes'
  assert memory(0x7d58,8)==(key if error==0 else old_sealed),('Failed seal promoted key',error)
  assert bool(c.word(0x3c00)&0x10)==(error==0),'MDReady did not match successful seal'
  assert not c.byte(0x7d78) and n.readlong(0x7b8e)==0
  seal_cases.append(error)
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),cases=cases,
             full_VRAM_CRAM_VSRAM_registers_equal=True,pending_predecessor_immutable=True,
             no_physical_prewrite=True,ordered_pending_then_hit=True,
             actual_seal_error_cases=seal_cases,
             limitations='Physical IRQ lifecycle and native timing are separate proofs.')
 path=R/'32x/generated/test-boss-bbz-hscroll-hardware.json'
 path.write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
