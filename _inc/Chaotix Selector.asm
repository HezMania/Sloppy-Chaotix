; Original World Entrance attraction icons survive into the selector fight.
; The source changes those five placed records to kind110/class0400..0408.
CB_SelectorInit:
 movem.l d0-d7/a0-a5,-(sp)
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
CB_SelectorIcons:
 dc.w $B64,$FC,$BDC,$FC,$BF4,$12C,$BA0,$12C,$B4C,$12C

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


