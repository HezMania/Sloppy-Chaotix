 org $7FF00
vdp_control_port:equ $C00004
v_vdp_buffer2:equ $FFFFF640
 cmpi.w #8,d1
 bls.s tiny
DMA:
        lea (vdp_control_port).l,a5
        lsr.w #1,d1
        move.w d1,d0
        andi.w #$FF,d0
        ori.w #$9300,d0
        move.w d0,(a5)
        lsr.w #8,d1
        ori.w #$9400,d1
        move.w d1,(a5)
        move.l a0,d3
        lsr.l #1,d3
        moveq #0,d0
        move.b d3,d0
        ori.w #$9500,d0
        move.w d0,(a5)
        lsr.l #8,d3
        moveq #0,d0
        move.b d3,d0
        ori.w #$9600,d0
        move.w d0,(a5)
        lsr.l #8,d3
        andi.w #$7F,d3
        ori.w #$9700,d3
        move.w d3,(a5)
        move.w d2,d0
        andi.w #$3FFF,d0
        ori.w #$4000,d0
        move.w d0,(a5)
        rol.w #2,d2
        andi.w #3,d2
        ori.w #$80,d2
        move.w d2,(v_vdp_buffer2).w
        move.w (v_vdp_buffer2).w,(a5)
        rts

tiny:
 move.l a0,d3
 move.w d2,d0
 andi.w #$3FFF,d0
 ori.w #$4000,d0
 swap d0
 rol.w #2,d2
 andi.w #3,d2
 move.w d2,d0
 ori.w #$80,d2
 move.w d2,($FFFFF640).l
 move.l d0,($C00004).l
 lea ($C00000).l,a5
 move.l (a0)+,(a5)
 cmpi.w #8,d1
 blo.s done
 move.l (a0)+,(a5)
done:
 movea.l d3,a0
 rts
