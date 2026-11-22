 org $7FF00
v_mars_objectposes: equ $FFFFC800
v_mars_objectfail: equ $FFFFF59C
v_mars_objectprevious: equ $FFFFF592
Mars_ObjectExchange: equ $11C8
Mars_SendObjectBulk:
        move.w d4,($A15120).l
        move.w d4,d3
        add.w d4,d3
        add.w d4,d3
        addq.w #3,d3
        andi.w #$FFFC,d3
        move.w d3,($A15122).l
        move.b #0,($A15107).l
        move.w d3,($A15110).l
        move.b #4,($A15107).l
        move.w #$600B,d0
        jsr (Mars_ObjectExchange).l
        tst.w d0
        bmi.s @cancel
        lea (v_mars_objectposes).w,a0
        lea ($A15112).l,a1
        lsr.w #2,d3
        subq.w #1,d3
@group:
        move.w (a0)+,(a1)
        move.w (a0)+,(a1)
        move.w (a0)+,(a1)
        move.w (a0)+,(a1)
        tst.b -11(a1)
        bpl.s @next
        move.w #510,d1
@room:
        tst.b -11(a1)
        bpl.s @next
        dbf d1,@room
        bra.s @timeout
@next:
        dbf d3,@group
        move.w #511,d1
@complete:
        cmpi.w #$600D,($A1512A).l
        beq.s @success
        dbf d1,@complete
@timeout:
        addq.w #1,(v_mars_objectfail).w
@cancel:
        move.b #0,($A15107).l
        move.w #$600D,($A15128).l
        move.w #-1,(v_mars_objectprevious).w
        moveq #-1,d0
        rts
@success:
        move.b #0,($A15107).l
        moveq #0,d0
        rts

