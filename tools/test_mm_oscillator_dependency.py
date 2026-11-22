"""Controlled native proof that MM gameplay never consumes legacy oscillators.

This is NOT a timing test. Two diagnostic ROMs restore the same real busy
savestate, then execute64 full native object/physics/camera/loader/candidate
steps with identical clocks and interrupts masked inside the proof only.
The normal unmasked busy tests independently retain their598/600 threshold.
"""
import ctypes as C,hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_mm_32x as t
import test_sound as em
ROOT=Path(__file__).resolve().parents[1];STEM=ROOT/'TEMPfolder/mm-osc-controlled-proof'

def prepare():
 class Captured(Exception):pass
 class Capture:
  def __init__(self,c):
   size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size);assert c.dll.retro_serialize(buf,size);STEM.with_suffix('.state').write_bytes(buf.raw);STEM.with_suffix('.json').write_text(json.dumps(dict(rom_path=str(t.ROM.resolve()),rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest())));raise Captured
 t.RenderState=Capture
 try:t.busy('auto',0,1,False,30,2)
 except Captured:pass

def run(kind):
 image=t.ROM.read_bytes();meta=json.loads(STEM.with_suffix('.json').read_text());assert hashlib.sha256(image).hexdigest()==meta['rom_sha256'];osc=t.address('OscillateNumDo');assert image[osc:osc+6]==bytes.fromhex('0c380006d005')
 asm=f''' org $7F000
 move.w #$2700,sr
 clr.l (a0)
 move.w #63,($FFFFA3F4).w
loop:
 addq.w #1,($FFFFFE04).w
 jsr (${t.address('ExecuteObjects'):X}).l
 jsr (${t.address('DeformLayers'):X}).l
 jsr (${t.address('ObjPosLoad'):X}).l
 jsr (${t.address('BuildCollisionCandidates'):X}).l
 jsr (${osc:X}).l
 jsr (${t.address('SynchroAnimate'):X}).l
 subq.w #1,($FFFFA3F4).w
 bpl.s loop
 move.w #1,($FFFFA3F2).w
pause:bra.s pause
'''
 stem=Path(str(STEM)+'-'+kind);stem.with_suffix('.asm').write_text(asm);p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
 b=bytearray(image);payload=stem.with_suffix('.bin').read_bytes();assert set(b[0x7f000:0x7f000+len(payload)])=={255};b[0x7f000:0x7f000+len(payload)]=payload
 if kind=='skip':struct.pack_into('>H',b,osc,0x4e75)
 struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b);em.test_rom=lambda:bytes(b);c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');state=STEM.with_suffix('.state').read_bytes();assert c.dll.retro_unserialize(C.create_string_buffer(state),len(state));slot=0xd000+127*74;assert c.word(slot)==0 and c.word(slot+2)==0;c.word(slot,7);c.word(slot+2,0xf000);c.word(0xa3f2,0)
 for n in range(200):
  c.run(1)
  if c.word(0xa3f2):break
 assert c.word(0xa3f2)==1,('Proofdidnotfinish',kind,c.word(0xfe04),c.word(0xa3f4))
 stem.with_suffix('.ram').write_bytes(bytes(c.byte(i)for i in range(65536)))

def compare():
 meta=json.loads(STEM.with_suffix('.json').read_text());a=Path(str(STEM)+'-base.ram').read_bytes();b=Path(str(STEM)+'-skip.ram').read_bytes();diff=[i for i in range(65536)if a[i]!=b[i]]
 ignored=set(range(0xfe5e,0xfea0))|set(range(0xfd02,0xfe00))|{0xf584,0xf585,0xf58e,0xf58f,0xf59a,0xf59b,0xf59e,0xf59f}
 unexpected=[hex(i)for i in diff if i not in ignored];assert not unexpected,('Observable native state changed',unexpected)
 report=dict(**meta,native_steps=64,identical_initial_savestate=True,controlled_clock_not_timing_test=True,full_128_object_bytes_identical=a[0xd000:0xf500]==b[0xd000:0xf500],camera_identical=a[0xf700:0xf760]==b[0xf700:0xf760],stage_motion_identical=a[0x9f20:0xa000]==b[0x9f20:0xa000],all_other_gameplay_ram_identical=True,allowed_differences=dict(unused_oscillator='FE5E..FE9F',stale_cpu_stack='FD02..FDFF (past258 valid placement-state bytes)',presentation_counters='F584/5 ack,F58E/F seq,F59A/B HUDfail,F59E/F publishcount'),actual_differences=[f'{i:04X}'for i in diff],unmasked_performance_remains_separate=True)
 (ROOT/'32x/generated/test-mm-oscillator-dependency.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:
  mode=sys.argv[1]if len(sys.argv)>1 else'all'
  if mode=='prepare':prepare()
  elif mode in('base','skip'):run(mode)
  elif mode=='compare':compare()
  else:
   for phase in('prepare','base','skip','compare'):
    p=subprocess.run([sys.executable,__file__,phase]);assert p.returncode==0,phase
  os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
