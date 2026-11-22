import os,sys,struct,subprocess
from pathlib import Path
r=Path.cwd();os.environ['ENGINE_TEST_LISTING']=str(r/'TEMPfolder/mm-graphics41.lst');sys.path.insert(0,'tools');from test_32x_sonic import address as a
source=(r/'_inc/AA Scenery.asm').read_text();body=source.split('AA_ApplyPalette:',1)[1].split('AA_FadePalette:',1)[0]
# Keep all original frame advancement and write behavior, with a RAM color cache.
body=body.replace('        move.w (a0)+,d6','        move.l a4,-(sp)\n        move.w (a0)+,d6',1)
body=body.replace('        lea (v_pal_buffer).w,a3','        lea (v_pal_buffer).w,a3\n        lea (v_pal_buffer+16).w,a4',1)
body=body.replace('        moveq #0,d1\n        move.b 1(a3),d0\n        move.b (a3),d1\n        lsl.w #2,d1\n        subq.b #1,d0\n        bgt.s @write\n        beq.s @advance','        move.b 1(a3),d0\n        subq.b #1,d0\n        bgt.s @held\n        beq.s @cursor')
body=body.replace('@advance:\n','@cursor:\n        moveq #0,d1\n        move.b (a3),d1\n        lsl.w #2,d1\n@advance:\n')
body=body.replace('        move.w (a2,d1.w),(a1,d3.w)','        move.w (a2,d1.w),d2\n        move.w d2,(a4)\n        move.w d2,(a1,d3.w)')
body=body.replace('        addq.w #3,a3\n        dbf d6,@color\n@done:\n        rts', '''        bra.s @next
@held:
        move.b d0,1(a3)
        move.w (a4),(a1,d3.w)
@next:
        addq.w #3,a3
        addq.w #2,a4
        dbf d6,@color
@done:
        movea.l (sp)+,a4
        rts''')
assert '@held:' in body
body=body.replace('bmi.s @done','bmi.w @done')
asm=' include "Constants.asm"\n include "Variables.asm"\n org $7F400\nMM_ApplyNormalPaletteCached:'+body
(r/'TEMPfolder/mm-palette-cached.asm').write_text(asm);q=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-','TEMPfolder/mm-palette-cached.asm,TEMPfolder/mm-palette-cached.bin,,TEMPfolder/mm-palette-cached.lst'],capture_output=True);assert not q.returncode,q.stdout
im=bytearray((r/'TEMPfolder/mm-graphics41.32x').read_bytes());b=(r/'TEMPfolder/mm-palette-cached.bin').read_bytes();assert im[0x7f400:0x7f400+len(b)]==b'\xff'*len(b);im[0x7f400:0x7f400+len(b)]=b
p=im.find(struct.pack('>HI',0x4eb9,a('AA_ApplyPalette')),a('MM_PaletteCycle'),a('MM_AnimateEarly'));assert p>=0;struct.pack_into('>I',im,p+2,0x7f400);struct.pack_into('>H',im,0x18e,sum(struct.unpack('>'+str((len(im)-512)//2)+'H',im[512:]))&65535);(r/'TEMPfolder/mm-palette-cached.32x').write_bytes(im);print('cachednormalpalette TEMP ready',len(b))

