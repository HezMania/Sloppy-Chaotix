import sys,json,struct,subprocess,re
from pathlib import Path
sys.path.insert(0,'tools');import test_ssz_32x as t
from test_32x_sonic import address
root=Path.cwd();base=(root/'sonic-engine.32x').read_bytes();p=root/'TEMPfolder/ssz-raster-bands';p.mkdir(exist_ok=True)
source=''' org $7FC00
 lea ($FFFFCC00).w,a1
 move.w ($FFFFF700).w,d0
 neg.w d0
 swap d0
 move.w d3,d4
 beq.s noFirst
 moveq #8,d6
 sub.w d4,d6
 bsr.w partial
 addq.w #2,a0
 moveq #26,d7
 bra.s full
noFirst:
 moveq #27,d7
full:
 move.w (a0)+,d2
 bmi.s fineFull
 move.w (a3,d2.w),d0
'''+(' move.l d0,(a1)+\n'*8)+''' bra.s next
fineFull:
 andi.w #$7FFF,d2
 lea ($%X).l,a2
 adda.w d2,a2
'''%address('SSZ_RasterFine')+(' moveq #0,d2\n move.b (a2)+,d2\n move.w (a3,d2.w),d0\n move.l d0,(a1)+\n'*8)+'''next:
 dbf d7,full
 tst.w d4
 beq.s done
 moveq #0,d3
 move.w d4,d6
 bsr.s partial
done:
 rts
partial:
 subq.w #1,d6
 move.w (a0),d2
 bmi.s finePartial
 move.w (a3,d2.w),d0
partialRow:
 move.l d0,(a1)+
 dbf d6,partialRow
 rts
finePartial:
 andi.w #$7FFF,d2
 add.w d3,d2
 lea ($%X).l,a2
 adda.w d2,a2
fineRow:
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 dbf d6,fineRow
 rts
'''%address('SSZ_RasterFine')
(p/'bands.asm').write_text(source);r=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-','TEMPfolder/ssz-raster-bands/bands.asm,TEMPfolder/ssz-raster-bands/bands.bin'],capture_output=True);assert not r.returncode,r.stdout
rom=bytearray(base);code=(p/'bands.bin').read_bytes();assert len(code)<768;assert rom[0x7fc00:0x7ff00]==bytes([255])*768
rom[0x7fc00:0x7fc00+len(code)]=code
start=address('SSZ_Deform');end=address('SSZ_UpdateAutoScroll');body=bytes(rom[start:end]);at=start+body.index(bytes.fromhex('43f8cc00'))
listing=(root/'sonic32x.lst').read_text();match=re.search(r'^([0-9A-F]{8})[^\n]*@rasterDone:',listing,re.M);assert match;target=int(match[1],16)
rom[at:at+12]=struct.pack('>HIHI',0x4eb9,0x7fc00,0x4ef9,target)
struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
(p/'patched.32x').write_bytes(rom)
def core(region):
 t.em.test_rom=lambda:bytes(rom)
 c=t.em.Core(root/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);return c
t.core=core;t.OUT=p;results={}
for mode in (1,3):
 for act in range(5):
  try:r=t.placed_performance('auto',act,mode,True)
  except AssertionError as e:r=e.args[0]
  results[f'{act+1}-{mode}']=r;print(mode,act+1,r['gameplay_updates'],r['presented_frames'],r['longest_renderer_hold'],flush=True)
(p/'report.json').write_text(json.dumps(results,indent=2)+'\n')
