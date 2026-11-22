"""Actual native MD pixel equivalence: uniform line scroll versus full plane.

Controlled state branches are correctness only. The emulator's32X visibility
flag isolates MD output; the same unmodified VDP renderer draws both branches.
No timing threshold or gameplay acceptance check is changed.
"""
import ctypes as C
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address,pixels
from test_boss_md_capture import chunks
from test_level_entry import request_stage
from boss_md_abi import md_records
ROOT=Path(__file__).resolve().parents[1]

def main(encounter):
 assert encounter == 5
 path=Path(os.environ['ENGINE_TEST_ROM']);rom=path.read_bytes();em.test_rom=lambda:rom
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.byte(0x7d7c,0);c.byte(0x7d7b,0)
 c.word(0xff84,1);c.byte(0xff97,0);c.byte(0xffe3,0);c.word(0xfff6,0)
 for a in (0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 request_stage(c,0x304 if encounter==3 else 0x604,encounter=encounter)
 settled=0
 for _ in range(1800):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  settled=settled+1 if c.byte(0xf600)==12 and c.byte(0xff8d)==encounter and c.byte(0xd005)==2 else 0
  if settled==120:break
 assert settled==120
 c.dll.retro_serialize_size.restype=C.c_size_t
 size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
 c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];c.dll.retro_unserialize.restype=C.c_bool
 def save():
  assert c.dll.retro_serialize(buffer,size)
  return bytes(buffer.raw)
 def restore(raw):assert c.dll.retro_unserialize(C.create_string_buffer(raw),size)
 def invoke(flag,dx,dy,scrollflags,capture=0):
  c.byte(0x7d7c,flag);c.byte(0x7d7e,capture)
  c.word(0xf700,(c.word(0xf700)+dx)&65535);c.word(0xf704,(c.word(0xf704)+dy)&65535)
  c.word(0xf616,c.word(0xf704));c.word(0xf61a,c.word(0xf700))
  code=f''' org $FF7E00
 move.w #$2700,sr
 jsr (${address('CB_DeformNativeArena'):X}).l
 move.b #{scrollflags},(${address('v_fg_scroll_flags'):X}).l
 move.b #{scrollflags},(${address('v_bg1_scroll_flags'):X}).l
 move.b #8,(${address('v_vbla_routine'):X}).l
 pea Returned(pc)
 move.w #$2700,-(sp)
 jmp (${address('VBlank'):X}).l
Returned:
 move.w #1,($FF7EFC).l
Stopped: bra.s Stopped
'''
  stem=ROOT/f'TEMPfolder/boss-fullplane-{os.getpid()}'
  stem.with_suffix('.asm').write_text(code)
  p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
  assert p.returncode==0,p.stdout+p.stderr
  callback=stem.with_suffix('.bin').read_bytes();assert len(callback)<0xfc
  for i,v in enumerate(callback):c.byte(0x7e00+i,v)
  c.word(0x7efc,0)
  raw=bytearray(save());pos=12
  while pos+5<len(raw):
   kind,n=struct.unpack_from('<BI',raw,pos);pos+=5
   if kind==1:
    struct.pack_into('<I',raw,pos+64,0xff7e00);struct.pack_into('<I',raw,pos+68,0x2700)
   if kind==8:
    assert n==64,'Recheck PicoVideo.debug_p ABI against primary pico_int.h'
    raw[pos+0x32]|=0x10 # PVD_KILL_32X; isolate actual MD pixels only.
   pos+=n
  restore(bytes(raw))
  for _ in range(8):
   c.run(1)
   if c.word(0x7efc):break
  assert c.word(0x7efc)==1
  c.run(1) # Complete one stable MD frame after the halted callback.
  state=chunks(save());regs=state[8][:32]
  assert regs[0xB]==(0 if flag else 3),('Wrong real VDP scroll mode',flag,regs[0xB])
  if capture:
   assert c.word(0x7d18)==0 and c.word(0x7d1a)>0
   records=[(n,stride,command)for n,stride,command,payload in md_records(c,0x3c00)]
   scroll=[r for r in records if r[0]!=65535 and (((r[2]>>16)&16383)|((r[2]&3)<<14))==0xfc00]
   assert [r[0] for r in scroll]==[4],('Captured scroll is not exactly four owned bytes',records)
   assert any(n==65535 and command&65535==0x8b00 for n,stride,command in records),records
  image=pixels(c)
  if not flag:
   table=bytes(c.byte(0xcc00+i)for i in range(896))
   assert all(table[i:i+4]==table[:4]for i in range(0,896,4)),('Completed Hscroll producer is nonuniform',encounter)
  return image,state
 rows=[];checked=0
 cases=((0,0,0,0),(30,1,0,0),(90,-1,1,0),(180,7,-1,0),(300,-7,8,0),(600,16,-8,5),(900,-16,16,10),(1200,31,-16,0),(1800,-31,0,0))
 for advance,dx,dy,flags in cases:
  c.byte(0x7d7c,0)
  for _ in range(advance):
   c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  # Live retro_run may stop halfway through a fill. Verify the completed
  # producer after the controlled callback, rather than bless partial RAM.
  initial=save();results=[]
  for flag in (0,1):
   restore(initial);results.append(invoke(flag,dx,dy,flags))
  restore(initial);captured=invoke(1,dx,dy,flags,1)
  assert captured[0]==results[1][0],('Captured full-plane MD pixels differ',advance)
  old,new=results[0][0],results[1][0]
  differences=[(x,y,old[y][x],new[y][x])for y in range(224)for x in range(320)if old[y][x]!=new[y][x]]
  assert not differences,('Actual MD pixels differ',encounter,advance,dx,dy,flags,differences[:12])
  assert len(set(v for row in old for v in row))>8,'MD reference is empty'
  checked+=320*224
  rows.append(dict(advance=advance,camera_delta=[dx,dy],scroll_flags=flags,actual_pixels_equal=True,captured_scroll_bytes=4,captured_scroll_mode=0x8b00))
  restore(initial);c.byte(0x7d7c,0)
 report=dict(rom_sha256=hashlib.sha256(rom).hexdigest(),encounter=encounter,cases=rows,actual_md_pixels=checked,reference_vdp_mode=3,experimental_vdp_mode=0,shared_32x_layer_hidden_only_for_md_correctness=True,state_saves_for_correctness_only=True,performance_verified=False)
 (ROOT/f'32x/generated/test-boss-fullplane-{encounter}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)

if __name__=='__main__':
 try:main(int(sys.argv[1]));sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
