"""Read-only production source: diagnostic ROM counts actual nonzero ring-height profiles."""
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_level_entry import request_stage
R=Path(__file__).resolve().parents[1]
def main(frames=1800):
 raw=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();image=bytearray(raw);target=address('CB_RingHeightNoHorizontalFlip');original=bytes(image[target:target+6]);assert original==bytes.fromhex('0240000fd240'),original.hex()
 assert image[0x95000:0x95200]==b'\xff'*512
 source=f''' org $95000
 move.w sr,-(sp)
 cmpi.b #3,($FFFFFF8D).w
 bne.s Done
 addq.l #1,($FFFF7FC0).l
 cmpi.w #191*16,d1
 bne.s Full
 addq.l #1,($FFFF7FC4).l
 bra.s Done
Full:
 cmpi.w #254*16,d1
 bne.s Other
 addq.l #1,($FFFF7FC8).l
 bra.s Done
Other:
 addq.l #1,($FFFF7FCC).l
Done:
 move.w (sp)+,ccr
 dc.b {','.join('$%02X'%b for b in original)}
 jmp (${target+6:X}).l
'''
 stem=R/f'TEMPfolder/ring-height-mix-{os.getpid()}';stem.with_suffix('.asm').write_text(source);p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 code=stem.with_suffix('.bin').read_bytes();image[0x95000:0x95000+len(code)]=code;image[target:target+6]=struct.pack('>HI',0x4ef9,0x95000);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 profile=address('CollArray1');assert raw[profile+191*16:profile+192*16]==b'\x07'*16;assert raw[profile+254*16:profile+255*16]==b'\x10'*16
 em.test_rom=lambda:bytes(image);c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 c.word(0xf5ac,2);request_stage(c,0x304,encounter=3)
 for _ in range(600):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 c.word(0x7bda,1);c.byte(0x7d79,1)
 for _ in range(480):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 def lng(a):return c.word(a)<<16|c.word(a+2)
 for a in range(0x7fc0,0x7fd0,2):c.word(a,0)
 start=c.word(0xfe04);ring=address('RingLoss');peak=0
 for video in range(frames):
  if video%300==0:
   a=next(a for a in range(0xd940,0xf500,74)if not lng(a))
   for i in range(74):c.byte(a+i,0)
   c.word(a,ring>>16);c.word(a+2,ring);c.word(a+16,c.word(0xd010));c.word(a+20,c.word(0xd014)-24);c.word(0xfe20,99)
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1);peak=max(peak,sum(lng(a)==ring for a in range(0xd940,0xf500,74)))
 report=dict(diagnostic_only=True,production_source_unchanged=True,state_saves=0,rom_sha256=hashlib.sha256(raw).hexdigest(),video_frames=frames,native_updates=(c.word(0xfe04)-start)&65535,peak_real_ring_actors=peak,nonzero_height_reads=lng(0x7fc0),shape191=lng(0x7fc4),shape254=lng(0x7fc8),other=lng(0x7fcc),profile191_all16_height7=True,profile254_all16_height16=True,not_performance_acceptance=True)
 (R/'32x/generated/probe-boss-ring-height-mix.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
