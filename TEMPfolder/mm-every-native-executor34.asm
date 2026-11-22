Hybrid32X equ 1
v_mars_objectcount equ $FFFFF590
v_mars_shieldpose equ $FFFFF596
v_mars_earlypublished equ $FFFFF598
v_zone equ $FFFFFE10
v_bbz_effects equ $FFFFF560
v_objspace equ $FFFFD000
v_player equ $FFFFD000
obRoutine equ 5
obRender equ 4
object_size equ 74
object_count equ 128
id_BBZ equ 2
DisplaySprite equ $1B072
 org $7FC00
ExecuteObjects:
        if Hybrid32X
        clr.w (v_mars_objectcount).w
        clr.w (v_mars_shieldpose).w
        clr.w (v_mars_earlypublished).w
        endc
        cmpi.b #id_BBZ,(v_zone).w
        bne.s @wallFlagsReady
        clr.b (v_bbz_effects+6).w
@wallFlagsReady:
        lea (v_objspace).w,a0
        moveq #object_count-1,d7
        cmpi.b #6,(v_player+obRoutine).w
        bhs.s @frozen
; Four slots per loop branch, with the original D7 at every callback.
@run:
 move.l (a0),d0
 beq.s @next0
 movea.l d0,a1
 jsr (a1)
@next0:
 lea object_size(a0),a0
 subq.w #1,d7
 move.l (a0),d0
 beq.s @next1
 movea.l d0,a1
 jsr (a1)
@next1:
 lea object_size(a0),a0
 subq.w #1,d7
 move.l (a0),d0
 beq.s @next2
 movea.l d0,a1
 jsr (a1)
@next2:
 lea object_size(a0),a0
 subq.w #1,d7
 move.l (a0),d0
 beq.s @next3
 movea.l d0,a1
 jsr (a1)
@next3:
 lea object_size(a0),a0
 subq.w #1,d7
 move.l (a0),d0
 beq.s @next4
 movea.l d0,a1
 jsr (a1)
@next4:
 lea object_size(a0),a0
 subq.w #1,d7
 move.l (a0),d0
 beq.s @next5
 movea.l d0,a1
 jsr (a1)
@next5:
 lea object_size(a0),a0
 subq.w #1,d7
 move.l (a0),d0
 beq.s @next6
 movea.l d0,a1
 jsr (a1)
@next6:
 lea object_size(a0),a0
 subq.w #1,d7
 move.l (a0),d0
 beq.s @next7
 movea.l d0,a1
 jsr (a1)
@next7:
 lea object_size(a0),a0
 dbf d7,@run
 rts
@frozen:
        moveq #31,d7
        bsr.s @run
        moveq #95,d7
@display:
        tst.l (a0)
        beq.s @skip
        tst.b obRender(a0)
        bpl.s @skip
        jsr (DisplaySprite).l
@skip:
        lea object_size(a0),a0
        dbf d7,@display
        rts
