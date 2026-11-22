 include "Constants.asm"
 include "Variables.asm"
CB_QueueSix: equ $3ADCBC
EB_Dirty: equ $154E38
EB_Record: equ $154E10
 org $3ADB48
CB_QueuePolygon:
 moveq #7,d6
 and.b $21(a6),d6
 addq.w #1,d6
 cmpi.w #3,d6
 blo.w @done
 cmpi.w #6,d6
 bhi.w @done
 beq.w CB_QueueSix
 ; Source mode3 also describes axis-aligned rectangles (SSZ's limbs).
 ; Compact only the exact original vertex ordering, without approximating
 ; sloped, reversed-winding or nonrectangular source geometry.
 cmpi.w #4,d6
 bne.s @ordinaryPolygon
 lea $30(a6),a1
 move.w (a1),d0
 cmp.w $C(a1),d0
 bne.s @ordinaryPolygon
 move.w 2(a1),d0
 cmp.w 6(a1),d0
 bne.s @ordinaryPolygon
 move.w 4(a1),d0
 cmp.w 8(a1),d0
 bne.s @ordinaryPolygon
 move.w $A(a1),d0
 cmp.w $E(a1),d0
 beq.w CB_QueueCompactPolygon
@ordinaryPolygon:
CB_QueuePolygonOriginal equ *
 move.w d6,d0
 lsl.w #2,d0
 lea $40(a6),a1
 suba.w d0,a1
 ; Dedicated draw types keep every source color distinct from control tags.
 move.w d6,d2
 addi.w #$C424,d2 ; 3/4/5 vertices -> C427/C428/C429
 or.w d3,d2
@fullVertices:
 move.w d6,d0
 lsl.w #2,d0
 lea $40(a6),a1
 suba.w d0,a1
 move.w (v_mars_objectcount).w,d0
 move.w d0,d7
 add.w d6,d0
 cmpi.w #128,d0
 bhi.w @done
 move.w d0,(v_mars_objectcount).w
 move.w d7,d0
 move.w d0,d1
 add.w d0,d0
 add.w d1,d0
 add.w d0,d0
 lea (v_mars_objectposes).w,a2
 adda.w d0,a2
 move.w (v_screenposx).w,d4
 move.w (v_screenposy).w,d5
 moveq #0,d1
 move.b $13(a6),d1
 add.w d1,d1
 ori.w #$C201,d1
@vertex:
 move.w (a1)+,d0
 add.w d4,d0
 move.w d0,(a2)+
 move.w (a1)+,d0
 add.w d5,d0
 move.w d0,(a2)+
 subq.w #1,d6
 beq.s @last
 move.w d1,(a2)+
 bra.s @vertex
@last:
 move.w d2,(a2)
 jmp (EB_Dirty).l
@done:rts

CB_QueueCompactPolygon:
 cmpi.w #126,(v_mars_objectcount).w
 bhi.s @done
 move.w (a1),d4
 move.w 2(a1),d5
 add.w (v_screenposx).w,d4
 add.w (v_screenposy).w,d5
 moveq #0,d2
 move.b $13(a6),d2
 add.w d2,d2
 ori.w #$C201,d2
 jsr (EB_Record).l
 move.w 8(a1),d4
 move.w $A(a1),d5
 add.w (v_screenposx).w,d4
 add.w (v_screenposy).w,d5
 move.w #$C426,d2
 or.w d3,d2
 jmp (EB_Record).l
@done:rts


