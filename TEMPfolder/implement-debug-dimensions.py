from pathlib import Path
p=Path('Variables.asm');s=p.read_bytes().decode('latin1');a=s.index('v_limittopdb:');b=s.index('\r\n\r\n',a);s=s[:a]+'''v_debugbounds: equ $FFFFFEF0 ; debug-only saved F720..F72F camera limits (16 bytes)
v_limittopdb: equ v_debugbounds+12 ; saved top2
v_limitbtmdb: equ v_debugbounds+6 ; saved bottom1'''.replace('\n','\r\n')+s[b:];p.write_bytes(s.encode('latin1'))
p=Path('_incObj/DebugMode.asm');s=p.read_bytes().decode('latin1');a=s.index('\t\tmove.w\t(v_limittop2)',s.index('Debug_Main:'));b=s.index('@heightdone:',a)+len('@heightdone:');s=s[:a]+'''        movem.l d0-d1/a1-a2,-(sp)
        lea (v_limitleft1).w,a1
        lea (v_debugbounds).w,a2
        moveq #3,d0
@saveBounds:
        move.l (a1)+,(a2)+
        dbf d0,@saveBounds
        movem.l (sp)+,d0-d1/a1-a2
        cmpi.b #id_Special,(v_gamemode).w
        beq.s @specialBounds
        bsr.w Debug_ApplyCameraBounds
        ; Detach the cursor from platforms without changing its coordinates.
        andi.b #$D7,obStatus(a0)
        bset #1,obStatus(a0)
        bra.s @heightdone
@specialBounds:
        clr.w (v_limittop2).w
        move.w #$720,(v_limitbtm1).w
        andi.w #$7FF,obY(a0)
        andi.w #$7FF,(v_screenposy).w
        andi.w #$3FF,(v_bgscreenposy).w
@heightdone:'''.replace('\n','\r\n')+s[b:]
a=s.index('        move.l #$7FF0000');b=s.index('loc_1D052:',a);s=s[:a]+s[b:]
a=s.index('loc_1D066:');b=s.index('\r\nDebug_ChgItem:',a);s=s[:a]+'''loc_1D066:
        bsr.w Debug_GetLevelExtents
        swap d0
        move.w #$FFFF,d0
        swap d1
        move.w #$FFFF,d1
        cmp.l d1,d2
        bls.s @yInBounds
        move.l d1,d2
@yInBounds:
        cmp.l d0,d3
        bls.s @xInBounds
        move.l d0,d3
@xInBounds:
        move.l d2,obY(a0)
        move.l d3,obX(a0)
'''.replace('\n','\r\n')+s[b:]
s=s.replace('\t\tmove.l\tobX(a0),d3\r\n','''        move.l obX(a0),d3
        tst.l d2
        bpl.s @positiveY
        moveq #0,d2
@positiveY:
        tst.l d3
        bpl.s @positiveX
        moveq #0,d3
@positiveX:
'''.replace('\n','\r\n'))
a=s.index('\t\tmove.w\td0,obX+2(a0)');b=s.index('\t\tcmpi.b\t#id_Special',a);s=s[:a]+'''        clr.l obVelX(a0)
        clr.w obInertia(a0)
        clr.w obSpinCharge(a0)
        clr.b $40(a0)
        andi.b #$D7,obStatus(a0)
        bset #1,obStatus(a0)
        movem.l d0/a1-a2,-(sp)
        lea (v_debugbounds).w,a1
        lea (v_limitleft1).w,a2
        moveq #3,d0
@restoreBounds:
        move.l (a1)+,(a2)+
        dbf d0,@restoreBounds
        movem.l (sp)+,d0/a1-a2
'''.replace('\n','\r\n')+s[b:]
s+='''
; Foreground layout dimensions, in 128-pixel chunks. Never wrap coordinates.
; D0/D1=max legal X/Y pixel; all other registers and the actor are preserved.
Debug_GetLevelExtents:
        moveq #0,d0
        move.w (v_lvllayout).w,d0
        bne.s @widthNonzero
        moveq #1,d0
@widthNonzero:
        cmpi.w #256,d0
        bls.s @widthReady
        move.w #256,d0
@widthReady:
        lsl.w #7,d0
        subq.w #1,d0
        moveq #0,d1
        move.w (v_lvllayout+4).w,d1
        bne.s @heightNonzero
        moveq #1,d1
@heightNonzero:
        cmpi.w #64,d1
        bls.s @heightReady
        moveq #64,d1
@heightReady:
        lsl.w #7,d1
        subq.w #1,d1
        rts

; Called only during debug. Camera limits differ from cursor limits by the
; viewport size. Preserve camera, parallax and complete 16.16 player positions.
Debug_ApplyCameraBounds:
        movem.l d0-d1,-(sp)
        bsr.w Debug_GetLevelExtents
        subi.w #319,d0
        bpl.s @cameraWidthReady
        moveq #0,d0
@cameraWidthReady:
        subi.w #223,d1
        bpl.s @cameraHeightReady
        moveq #0,d1
@cameraHeightReady:
        clr.w (v_limitleft1).w
        clr.w (v_limitleft2).w
        clr.w (v_limittop1).w
        clr.w (v_limittop2).w
        move.w d0,(v_limitright1).w
        move.w d0,(v_limitright2).w
        move.w d1,(v_limitbtm1).w
        move.w d1,(v_limitbtm2).w
        movem.l (sp)+,d0-d1
        rts
'''.replace('\n','\r\n');p.write_bytes(s.encode('latin1'))
for name in ['_inc/DeformLayers.asm','_inc/DeformLayers (JP1).asm']:
 p=Path(name);s=p.read_bytes().decode('latin1');needle='        bsr.w ScrollHoriz\r\n        bsr.w ScrollVertical';assert needle in s;s=s.replace(needle,'        tst.w (v_debuguse).w\r\n        bne.w Debug_DeformCamera\r\n'+needle,1);needle='\t\tbsr.w\tDynamicLevelEvents\r\n';assert needle in s;s=s.replace(needle,needle+'Debug_DeformCameraContinuation equ *\r\n',1)
 needle='World_ScriptDeform:';s=s.replace(needle,'''Debug_DeformCamera:
        jsr (Debug_ApplyCameraBounds).l
        bsr.w ScrollHoriz
        bsr.w ScrollVertical
        bra.w Debug_DeformCameraContinuation

'''.replace('\n','\r\n')+needle,1);p.write_bytes(s.encode('latin1'))
