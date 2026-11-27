"""Read-only workload diagnostic: count real native palette requests, no saves."""
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from boss_combat_entry import enter
R=Path(__file__).resolve().parents[1]
def main():
 raw=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();at=address('CB_QueuePalette');first=raw[at:at+6];assert first[:4]==bytes.fromhex('48e7fff0')
 stem=R/f'TEMPfolder/palette-count-{os.getpid()}';stem.with_suffix('.asm').write_text(' org $95400\n move.w sr,-(sp)\n move.l d0,-(sp)\n addq.l #1,($FF7D80).l\n moveq #0,d0\n move.w d1,d0\n addq.l #1,d0\n add.l d0,($FF7D84).l\n move.l (sp)+,d0\n move.w (sp)+,ccr\n dc.b '+','.join('$%02X'%x for x in first)+f'\n jmp (${at+6:X}).l\n')
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<1024 and raw[0x95400:0x95400+len(code)]==b'\xff'*len(code)
 image=bytearray(raw);image[0x95400:0x95400+len(code)]=code;image[at:at+6]=struct.pack('>HI',0x4ef9,0x95400);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 em.test_rom=lambda:bytes(image);c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 entry=enter(c,0x204,2)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 c.word(0x7d80,0);c.word(0x7d82,0);c.word(0x7d84,0);c.word(0x7d86,0)
 start=c.word(0xfe04);ring=address('RingLoss');slots=range(0xd940,0xf500,74);peak=0;phases=set();bursts=0
 for video in range(1800):
  if video%300==0:
   a=next(a for a in slots if not ptr(a))
   for i in range(74):c.byte(a+i,0)
   c.word(a,ring>>16);c.word(a+2,ring);c.word(a+16,c.word(0xd010));c.word(a+20,c.word(0xd014)-24);c.word(0xfe20,99);bursts+=1
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1);peak=max(peak,sum(ptr(a)==ring for a in slots))
  root=c.word(0x9e80)
  if root:phases.add(c.byte(root+0x25))
 r=dict(base_rom_sha256=hashlib.sha256(raw).hexdigest(),diagnostic_rom_sha256=hashlib.sha256(image).hexdigest(),video_frames=1800,native_updates=(c.word(0xfe04)-start)&65535,actual_palette_calls=ptr(0x7d80),requested_source_colors=ptr(0x7d84),ring_bursts=bursts,peak_ring_actors=peak,source_root_phases=sorted(phases),cold_owned_entry=entry,no_state_save_load=True,workload_not_reduced=True,performance_acceptance=False)
 (R/'32x/generated/probe-bbz-palette-calls.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
