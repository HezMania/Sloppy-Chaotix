from pathlib import Path
p=Path('_inc/MM Objects.asm');s=p.read_text();s=s.replace('MM_RenderY: equ v_mm_motion+14','MM_RenderY: equ v_mm_motion+14\nMM_SourceBoundsValid: equ v_mm_motion+$21\nMM_SourceBounds: equ v_mm_motion+$22\nMM_SourceCamera: equ v_mm_motion+$2A')
s=s.replace('MM_SetSpawnBounds:\n','''MM_SetSpawnBounds:
 tst.b (MM_SourceBoundsValid).w
 beq.s @rebuild
 move.w (v_screenposx).w,d0
 swap d0
 move.w (v_screenposy).w,d0
 cmp.l (MM_SourceCamera).w,d0
 bne.s @rebuild
 movem.w (MM_SourceBounds).w,d1-d4
 rts
@rebuild:
 move.w (v_screenposx).w,(MM_SourceCamera).w
 move.w (v_screenposy).w,(MM_SourceCamera+2).w
 move.b #1,(MM_SourceBoundsValid).w
''')
s=s.replace('@top:\n sub.w d3,d4\n rts\nMM_Unload:','@top:\n sub.w d3,d4\n movem.w d1-d4,(MM_SourceBounds).w\n rts\nMM_Unload:')
pos=s.index('MM_ChildDisplay:');s=s[:pos]+'''MM_ShouldSpawnPlacement:
 ; a0 points at the six-byte editor placement. Preserve loader scan state.
 movem.l d1-d5,-(sp)
 bsr.w MM_SetSpawnBounds
 move.w (a0),d0
 sub.w d1,d0
 cmp.w d2,d0
 bhi.s @outside
 move.w 2(a0),d0
 andi.w #$1FFF,d0
 sub.w d3,d0
 cmp.w d4,d0
 bhi.s @outside
 moveq #0,d0
 bra.s @done
@outside:
 moveq #1,d0
@done:
 movem.l (sp)+,d1-d5
 rts
''' +s[pos:];p.write_text(s)
p=Path('Variables.asm');s=p.read_text().replace('v_mm_motion: equ $FFFF9F20 ; MM-exclusive32bytes; parallax begins9F40','v_mm_motion: equ $FFFF9F20 ; MM-exclusive48bytes; source motion20..3F, point bounds40..4F');p.write_text(s)
p=Path('_inc/BBZ Object Loading.asm');s=p.read_text();needle='''        move.w (v_screenposx).w,d6
        andi.w #$FF80,d6
        move.w (v_screenposy).w,d7
        andi.w #$FF80,d7
''';assert needle in s;s=s.replace(needle,'''        move.w (v_screenposx).w,d6
        move.w (v_screenposy).w,d7
        cmpi.b #id_MM,(v_zone).w
        bne.s @cell128
        ; Exact112px source top margin needs64px scans: a128px scan can
        ; postpone an entering point until it is already in the viewport.
        andi.w #$FFC0,d6
        andi.w #$FFC0,d7
        bra.s @cellReady
@cell128:
        andi.w #$FF80,d6
        andi.w #$FF80,d7
@cellReady:
''')
needle='''@spawn:
        ; Mark only successful allocations;''';assert needle in s;s=s.replace(needle,'''@spawn:
        cmpi.b #id_MM,(v_zone).w
        bne.s @allocate
        move.b 4(a0),d0
        andi.w #$7F,d0
        cmpi.w #$65,d0
        beq.s @marinaPoint
        cmpi.w #$67,d0
        blo.s @allocate
        cmpi.w #$6A,d0
        bls.s @marinaPoint
        cmpi.w #$6E,d0
        blo.s @allocate
        cmpi.w #$6F,d0
        bhi.s @allocate
@marinaPoint:
        jsr (MM_ShouldSpawnPlacement).l
        tst.w d0
        bne.w @outsidePlacement
@allocate:
        ; Mark only successful allocations;''');p.write_text(s)
