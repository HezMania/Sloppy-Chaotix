import os,sys,struct,subprocess
from pathlib import Path
r=Path.cwd();os.environ['ENGINE_TEST_LISTING']=str(r/'TEMPfolder/mm-unroll31.lst');sys.path.insert(0,'tools');from test_32x_sonic import address as a
raw=(r/'TEMPfolder/mm-unroll31.32x').read_bytes();im=bytearray(raw)
# Mainloop pre-wait hook is the unique JSR SignpostArtLoad.
sign=a('SignpostArtLoad');site=next(p for p in range(a('Level_MainLoop'),a('Level_ChkDemo'),2) if im[p:p+2]==bytes.fromhex('6100') and p+2+struct.unpack_from('>h',im,p+2)[0]==sign)-4;assert im[site:site+2]==bytes.fromhex('6100')
asm=f''' org $7F400
Main:
 jsr (${a('SynchroAnimate'):X}).l
 jsr (${sign:X}).l
 cmpi.b #5,($FFFFFE10).w
 bne.w mainDone
 cmpi.b #12,($FFFFF600).w
 bne.w mainDone
 movem.l d0-d7/a0-a6,-(sp)
 move.l #$FF6C00,($FF73F0).l
 move.w #1,($FF73F6).l
 movem.l ($FFFFF700).w,d0-d7
 movem.l d0-d7,($FFFFFF10).w
 movem.l ($FFFFF754).w,d0-d1
 movem.l d0-d1,($FFFFFF30).w
 jsr (${a('LoadTilesAsYouMove'):X}).l
 clr.w ($FF73F6).l
 move.w #$AA55,($FF73F8).l
 movem.l (sp)+,d0-d7/a0-a6
mainDone:rts
Early:
 jsr (${a('Mars_ConsumeFrame'):X}).l
 cmpi.b #5,($FFFFFE10).w
 bne.w earlyDone
 cmpi.b #12,($FFFFF600).w
 bne.w earlyDone
 cmpi.w #$AA55,($FF73F8).l
 bne.w earlyDone
 movem.l d0-d7/a0-a6,-(sp)
 clr.w ($FF73F8).l
 move.w #$100,($A11100).l
wait: btst #0,($A11100).l
 bne.s wait
 lea ($C00004).l,a5
 lea ($FF6C00).l,a4
flush:
 cmpa.l ($FF73F0).l,a4
 bhs.s finish
 move.w (a4)+,d1
 move.w (a4)+,d2
 move.w (a4)+,(a5)
 move.w d1,d0
 lsr.w #1,d0
 ori.w #$9300,d0
 move.w d0,(a5)
 move.w #$9400,(a5)
 move.l a4,d0
 lsr.l #1,d0
 move.w d0,d3
 andi.w #$FF,d3
 ori.w #$9500,d3
 move.w d3,(a5)
 lsr.w #8,d0
 ori.w #$9600,d0
 move.w d0,(a5)
 move.w #$977F,(a5)
 move.w d2,d0
 andi.w #$3FFF,d0
 ori.w #$4000,d0
 move.w d0,(a5)
 move.w #$83,($FFFFF642).w
 move.w ($FFFFF642).w,(a5)
 adda.w d1,a4
 bra.s flush
finish:
 move.w #$8F02,(a5)
 move.w #0,($A11100).l
 movem.l (sp)+,d0-d7/a0-a6
earlyDone:rts
Late:
 cmpi.b #5,($FFFFFE10).w
 bne.s lateOriginal
 cmpi.b #12,($FFFFF600).w
 beq.s lateDone
lateOriginal:jmp (${a('LoadTilesAsYouMove'):X}).l
lateDone:rts
Capture:
 tst.w ($FF73F6).l
 beq.w captureOriginal
 movem.l d1-d7/a0-a4,-(sp)
 movea.l ($FF73F0).l,a1
 move.l a1,d0
 add.l d1,d0
 addq.l #6,d0
 cmpi.l #$FF73E0,d0
 bhi.s overflow
 move.w d1,(a1)+
 move.w d2,(a1)+
 move.w #$8F02,d0
 move.l 48(sp),d3
 cmpi.l #${a('MM_StreamPackedColumn'):X},d3
 blo.s incReady
 cmpi.l #${a('MM_UploadStagedStrip'):X},d3
 bhs.s incReady
 move.w #$8F80,d0
incReady:move.w d0,(a1)+
 move.w d1,d0
 lsr.w #2,d0
 subq.w #1,d0
copy: move.l (a0)+,(a1)+
 dbf d0,copy
 move.l a1,($FF73F0).l
 movem.l (sp)+,d1-d7/a0-a4
 rts
overflow:illegal
captureOriginal:
 dc.b {','.join('$%02X'%x for x in raw[a('MM_UploadStagedStrip'):a('MM_UploadStagedStrip')+6])}
 jmp (${a('MM_UploadStagedStrip')+6:X}).l
Demo:
 jsr (${a('AnimateLevelGfx'):X}).l
 jmp Late
'''
# F642 must use actual v_vdp_buffer2!
import re
lst=(r/'TEMPfolder/mm-unroll31.lst').read_text();m=re.search(r'=([0-9A-F]+)[^\n]*\bv_vdp_buffer2:',lst);assert m;asm=asm.replace('$FFFFF642','$%08X'%int(m[1],16))
p=r/'TEMPfolder/mm-queuedstream.asm';p.write_text(asm);q=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-',str(p)+','+str(p.with_suffix('.bin'))+',,'+str(p.with_suffix('.lst'))],capture_output=True);assert not q.returncode,q.stdout
b=p.with_suffix('.bin').read_bytes();assert len(b)<0xB00 and im[0x7f400:0x7f400+len(b)]==b'\xff'*len(b);im[0x7f400:0x7f400+len(b)]=b
listing=p.with_suffix('.lst').read_text()
def label(n):return int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+n+':',listing,re.M)[1],16)
im[site:site+8]=struct.pack('>HIH',0x4eb9,label('Main'),0x4e71);struct.pack_into('>I',im,a('VBla_08')+2,label('Early'));struct.pack_into('>HI',im,a('MM_UploadStagedStrip'),0x4ef9,label('Capture'))
demo=a('Demo_Time');im[demo:demo+10]=struct.pack('>HIHH',0x4eb9,label('Demo'),0x4e71,0x4e71)
struct.pack_into('>H',im,0x18e,sum(struct.unpack('>'+str((len(im)-512)//2)+'H',im[512:]))&65535);(r/'TEMPfolder/mm-queuedstream.32x').write_bytes(im);print('queuedstream candidate',len(b),hex(site))

