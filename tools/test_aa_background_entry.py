"""Selected AA initial background, checkpoint retry and hub-entry checks."""
import ctypes as C,os,json,hashlib,struct,subprocess
from pathlib import Path
import test_sound as em
from test_spring2 import address
from test_level_entry import enter_stage
from build_aa_full_background import rows_for
R=Path(__file__).resolve().parents[1];rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes()
c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);results=[]
def long(a,v):c.word(a,v>>16);c.word(a+2,v)
def vram():
 size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size);assert c.dll.retro_serialize(buf,size);raw=buf.raw;at=12
 while at+5<len(raw):
  kind,n=struct.unpack_from('<BI',raw,at);at+=5
  if kind==3:
   part=raw[at:at+n];out=bytearray(n);out[::2]=part[1::2];out[1::2]=part[::2];return bytes(out)
  at+=n
 raise AssertionError('No VDP VRAM')
def check(act,time,entry):
 assert c.byte(0xf600)==12 and c.word(0xfe10)==0x400+act and c.word(0xff98)==time,('Wrong entry',entry,act,time)
 raw=vram();source=rows_for(R,act+1);bg=c.word(0xf70c);expected=bytearray(4096)
 for row in range(16):
  y=(bg&0xfff0)-16+row*16;dest=(y&0xf0)*16;expected[dest:dest+256]=source[(y&0x7f0)//16]
 actual=raw[0xe000:0xf000];bad=sum(a!=b for a,b in zip(actual,expected));assert bad==0,('Incomplete initial background',act+1,time,entry,'different bytes',bad,'backgroundY',bg)
 results.append(dict(act=act+1,time=time,entry=entry,background_bytes=4096,player_input='none'))
def hook(label,subtype=0,arg=None):
 slots=[a for a in range(0xd940,0xf500,74)if not(c.word(a)|c.word(a+2))];assert slots;a=slots[-1]
 text=' org $FFFFA300\n movem.l d0-d7/a0-a6,-(sp)\n'
 if arg is not None:text+=f' moveq #{arg},d0\n'
 text+=f' jsr (${address(label):X}).l\n movem.l (sp)+,d0-d7/a0-a6\n clr.l (a0)\n rts\n'
 stem=R/f'TEMPfolder/aa-background-hook-{os.getpid()}';stem.with_suffix('.asm').write_text(text)
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa300+i,b)
 for i in range(74):c.byte(a+i,0)
 c.word(a+16,c.word(0xd010));c.word(a+20,c.word(0xd014));c.byte(a+0x2c,subtype);long(a,0xffffa300);c.run(3)
for act in range(5):
 for time in (0,2,4,6):
  c.byte(0xfe30,0);c.word(0xff98,time);enter_stage(c,0x400+act);check(act,time,'initial')
  hook('Lamp_StoreInfo',1);assert c.byte(0xfe30)==1,'Checkpoint not stored'
  c.word(0xfe02,1);c.run(480);check(act,time,'checkpoint retry')
  c.byte(0xfe30,0);enter_stage(c,0x800);c.word(address('v_world_time')&65535,time);c.byte((address('v_world_progress')&65535)+2,act+1)
  hook('World_RequestAttraction',arg=2);c.run(480);check(act,time,'World Entrance destination')
  print('PASS',act+1,time,flush=True)
r=dict(rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),selected_tests=['Initial rendering','Retries and World Entrance entry'],region='NTSC',cases=results,no_player_movement_required=True,reference='Editable full background blocks/chunks/layout',timing_tests_not_run=True)
(R/'32x/generated/test-aa-background-entry.json').write_text(json.dumps(r,indent=2)+'\n');print('PASS',len(results),'background entry cases',r['rom_sha256'])
