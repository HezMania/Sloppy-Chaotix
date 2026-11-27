; Original World Entrance attraction icons survive into the selector fight.
; The source changes those five placed records to kind110/class0400..0408.
CB_SelectorInit:
 movem.l d0-d7/a0-a5,-(sp)
 ; The native start table supplies Sonic's center. Finish retail's feet
 ; placement once using each initialized character's actual radius.
 lea (v_player).w,a1
 bsr.w CB_SelectorPlaceFeet
 lea (v_tails).w,a1
 bsr.w CB_SelectorPlaceFeet
 ; Retail World Entrance retains these two side launchers when converting
 ; them to kind110/class800,802 (loc_8A7FA8). The standalone arena must
 ; supply their original placements; missile/segmented attacks use them.
 lea CB_SelectorAnchors(pc),a5
 moveq #1,d7
@anchor:
 moveq #6,d0
 jsr (CB_Allocate).l
 bmi.w @fault
 move.w #$110,6(a0)
 move.w #$0080,4(a0)
 move.w (a5)+,8(a0)
 move.w (a5)+,$C(a0)
 move.w (a5)+,$24(a0)
 move.w #$8000,$20(a0)
 move.l #CB_unk_9BE95A,$10(a0)
 movea.l a0,a4
 jsr (FindFreeObj).l
 bne.s @anchorNext
 move.l #CB_SelectorMDAnchor,(a1)
 move.w a4,$40(a1)
 move.b #4,obRender(a1)
 move.w #4*$80,obPriority(a1)
 move.b #64,obActWid(a1)
@anchorNext:
 dbf d7,@anchor
 ; The original lift/bumper is a Mega Drive mapping, not a 32X compound.
 ; Its collision actor is allocated by the source on the next update.
 jsr (FindFreeObj).l
 bne.s @bumperReady
 move.l #CB_SelectorMDBumper,(a1)
 move.b #4,obRender(a1)
 move.w #4*$80,obPriority(a1)
 move.b #96,obActWid(a1)
@bumperReady:
 lea CB_SelectorIcons(pc),a5
 moveq #4,d7
 moveq #0,d6
@icon:
 moveq #6,d0
 jsr (CB_Allocate).l
 bmi.w @fault
 move.w #$110,6(a0)
 move.w #$8080,4(a0)
 move.w (a5)+,8(a0)
 move.w (a5)+,$C(a0)
 move.w #$400,$24(a0)
 move.b d6,$25(a0)
 addq.w #2,d6
 move.w #$2414,$22(a0)
 move.w #$2000,$20(a0)
 movea.l a0,a4
 jsr (FindFreeObj).l
 bne.s @next
 move.l #CB_SelectorMDIcon,(a1)
 move.w a4,$40(a1)
 move.b #4,obRender(a1)
 move.w #4*$80,obPriority(a1)
 move.b #64,obActWid(a1)
@next:
 dbf d7,@icon
 movem.l (sp)+,d0-d7/a0-a5
 rts
@fault:
 movem.l (sp)+,d0-d7/a0-a5
 jmp (CB_ControllerFault).l
CB_SelectorPlaceFeet:
 tst.l (a1)
 beq.s @done
 moveq #0,d0
 move.b obHeight(a1),d0
 bne.s @radiusReady
 moveq #$13,d0 ; First-update fallback matches the native Sonic start.
@radiusReady:
 move.w #$BC,d1
 sub.w d0,d1
 move.w d1,obY(a1)
 clr.w obY+2(a1)
 clr.w obVelY(a1)
@done:
 rts
CB_SelectorIcons:
 dc.w $B64,$FC,$BDC,$FC,$BF4,$12C,$BA0,$12C,$B4C,$12C
CB_SelectorAnchors:
 dc.w $B38,$D0,$800,$C08,$D0,$802

; These five mappings were Mega Drive sprites in retail, so reuse the exact
; existing World Entrance native maps and resident art instead of recoloring.
CB_SelectorMDIcon:
 movea.w $40(a0),a2
 cmpi.w #$110,6(a2)
 bne.s @delete
 cmpi.b #4,$24(a2)
 bne.s @delete
 move.l $10(a2),d2
 lea CB_SelectorMDPointers(pc),a1
 moveq #4,d0
@find:
 cmp.l (a1)+,d2
 beq.s @found
 dbf d0,@find
 rts
@found:
 moveq #11,d1
 sub.w d0,d1
 move.w d1,d0
 move.w $20(a2),d1
 andi.w #$E000,d1
 move.w 8(a2),obX(a0)
 move.w $C(a2),obY(a0)
 move.b 5(a2),d2
 andi.b #$80,d2
 beq.s @hidden
 jsr (World_SetMD).l
 jmp (DisplaySprite).l
@hidden:rts
@delete:jmp (DeleteObject).l
CB_SelectorMDPointers:
 dc.l CB_unk_9BE984,CB_unk_9BE9AE,CB_unk_9BE9D8,CB_unk_9BEA02,CB_unk_9BEA2C

CB_SelectorMDBumper:
 cmpi.b #6,(v_egg_encounter).w
 bne.w CB_SelectorMDDelete
 move.w (CB_Work+2).w,d0
 beq.w CB_SelectorMDHidden
 movea.w d0,a2
 cmpi.w #$110,6(a2)
 bne.w CB_SelectorMDDelete
 cmpi.b #2,$24(a2)
 bne.w CB_SelectorMDDelete
 bra.s CB_SelectorMDWorld
CB_SelectorMDAnchor:
 cmpi.b #6,(v_egg_encounter).w
 bne.w CB_SelectorMDDelete
 movea.w $40(a0),a2
 cmpi.w #$110,6(a2)
 bne.w CB_SelectorMDDelete
 cmpi.b #8,$24(a2)
 bne.w CB_SelectorMDDelete
CB_SelectorMDWorld:
 move.l $10(a2),d2
 lea CB_SelectorMDBumperPointers(pc),a1
 moveq #4,d0
@find:
 cmp.l (a1)+,d2
 beq.s @found
 dbf d0,@find
 rts
@found:
 moveq #6,d1
 sub.w d0,d1
 move.w d1,d0
 move.w $20(a2),d1
 andi.w #$E000,d1
 move.w 8(a2),obX(a0)
 move.w $C(a2),obY(a0)
 btst #7,5(a2)
 beq.s CB_SelectorMDHidden
 jsr (World_SetMD).l
 jmp (DisplaySprite).l
CB_SelectorMDHidden:rts
CB_SelectorMDDelete:jmp (DeleteObject).l
CB_SelectorMDBumperPointers:
 dc.l CB_unk_9BE8E8,CB_unk_9BE918,CB_unk_9BE948,CB_unk_9BE95A,CB_unk_9BE972


