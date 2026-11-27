"""Check cached raster output against retail table expansion; diagnostic ROM only."""
import os,sys,re,struct,subprocess,json,hashlib,random
from pathlib import Path
sys.path.insert(0,str(Path('tools').resolve()))
import test_sound as em
from test_32x_sonic import address,physical_rom_offset,wait_mapped_title
R=Path.cwd();stem=Path(os.environ.get('ENGINE_TEST_STEM',str(R/'TEMPfolder/combi-hub-ntsc-preview')));os.environ['ENGINE_TEST_LISTING']=str(stem.with_suffix('.lst'))
rom=bytearray(stem.with_suffix('.32x').read_bytes());cpu=0x8d7000
asm=R/'TEMPfolder/combi-raster-equivalence-observer.asm'
asm.write_text(f''' org ${cpu:X}
loop:
 tst.w ($FFFF7F00).l
 beq.s loop
 lea ($FFFF9F20).w,a3
 movea.l ($FFFF7F02).l,a0
 move.w ($FFFF7F06).l,d3
 jsr (${address('World_FillRaster'):X}).l
 clr.w ($FFFF7F00).l
 bra.s loop
''')
p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(asm)+','+str(asm.with_suffix('.bin'))],capture_output=True);assert p.returncode==0,p.stdout+p.stderr
code=asm.with_suffix('.bin').read_bytes();assert rom[0x57000:0x57000+len(code)]==b'\xff'*len(code);rom[0x57000:0x57000+len(code)]=code
struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
em.test_rom=lambda:bytes(rom);c=em.Core(R/'tools/32x/picodrive_libretro.dll');c.run(720);wait_mapped_title(c);c.buttons={3};c.run(2);c.buttons.clear();c.run(480)
ptr=lambda a:c.word(a)<<16|c.word(a+2)
a=next(a for a in range(0xd940,0xf500,74)if not ptr(a));c.word(a,cpu>>16);c.word(a+2,cpu);c.word(0x7f00,0);c.run(2)
# Current runtime calls have partial=0; exercise all source maps, clock fractions,
# camera changes, repeated stationary frames, source transitions and invalidation.
rng=random.Random(576);fine=(R/'artunc/World Scenery/World_RasterFine25.bin').read_bytes();checks=0
for cycle in range(5):
 for table in (13,14,15,16):
  src=address(f'World_Raster{table}');data=(R/f'artunc/World Scenery/World_Raster{table}.bin').read_bytes();refs=[]
  for k in struct.unpack('>28H',data[:56]):refs.extend(fine[k&32767:(k&32767)+8]if k&32768 else [k]*8)
  assert len(refs)==224
  for move in range(8):
   camera=(cycle*653+table*97+move*23)&0xffff;c.word(0xf700,camera)
   for off in list(range(0,44,4))+[44,64]:c.word(0x9f20+off,rng.randrange(65536))
   for tick in range(8):
    if tick%4==0:c.word(0x9f48,(c.word(0x9f48)-1)&65535)
    if tick==3:c.byte(0x9f6a,0) # explicit stage-cache invalidation
    c.word(0x7f02,src>>16);c.word(0x7f04,src);c.word(0x7f06,0);c.word(0x7f00,1);c.run(1);assert c.word(0x7f00)==0
    expected=[((-camera&65535)<<16)|c.word(0x9f20+off)for off in refs]
    actual=[ptr(0xcc00+line*4)for line in range(224)];assert actual==expected,(cycle,table,move,tick,next(i for i,(a,b)in enumerate(zip(actual,expected))if a!=b));checks+=1
report=dict(passed=True,cases=checks,scanlines=checks*224,source_maps=[13,14,15,16],runtime_partial=0,exact_output=True,rom_sha256=hashlib.sha256(stem.with_suffix('.32x').read_bytes()).hexdigest())
(R/'TEMPfolder/combi-hub-raster-equivalence.json').write_text(json.dumps(report,indent=2));print(report,flush=True);os._exit(0)

