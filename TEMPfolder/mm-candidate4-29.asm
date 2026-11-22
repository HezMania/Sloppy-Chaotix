 org $7F000
MM_RefreshCandidateSizes equ $2A198
MM_RingCandidateWidth equ $2E
Spikes equ $1A84C
obColType equ $28
obRender equ $4
obX equ $10
obY equ $14
v_lvlobjspace equ $FFFFD940
v_mm_candidate_sizes equ $FFFF9F50
v_player equ $FFFFD000
v_react_partner equ $FFFFA100
v_react_positions equ $FFFFA200
v_react_primary equ $FFFFA000
v_react_primary_onlyrings equ $FFFFF5A8
v_tails equ $FFFFD4A0
MM_BuildCollisionCandidates:
        movem.l a0/a2/a6,-(sp)
        move.b #1,(v_react_primary_onlyrings).w
        jsr (MM_RefreshCandidateSizes).l
        movea.w (v_player+obX).w,a0
        movea.w (v_tails+obX).w,a2
        move.w (v_player+obY).w,d0
        swap d0
        move.w (v_tails+obY).w,d0
        movea.l d0,a6
        move.w (v_player+obX).w,(v_react_positions).w
        move.w (v_player+obY).w,(v_react_positions+2).w
        move.w (v_tails+obX).w,(v_react_positions+4).w
        move.w (v_tails+obY).w,(v_react_positions+6).w
        lea (v_lvlobjspace).w,a1
        lea (v_react_primary+2).w,a3
        lea (v_react_partner+2).w,a4
        lea (v_mm_candidate_sizes-4).w,a5
        moveq #23,d6
loop:
@object_0:
        tst.b obRender(a1)
        bpl.w @next_0
        moveq #0,d2
        moveq #0,d0
        move.b obColType(a1),d0
        cmpi.b #$47,d0
        beq.s @ring_0
        tst.b d0
        bne.s @size_0
        cmpi.l #Spikes,(a1)
        bne.w @next_0
        moveq #4,d0
        moveq #1,d2
        swap d2
@size_0:
        andi.w #$3F,d0
        beq.w @next_0
        add.w d0,d0
        move.w @widths_0-2(pc,d0.w),d4
        add.w d0,d0
        move.w (a5,d0.w),d5
        move.w 2(a5,d0.w),d7
        bra.w @sized_0
@widths_0:
        incbin "artunc/MM Candidate Widths.bin"
@ring_0:
        moveq #MM_RingCandidateWidth,d4
        move.w 28(a5),d5
        move.w 30(a5),d7
        move.w obX(a1),d2
        move.w obY(a1),d3
        move.w a0,d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner_0
        move.l a6,d0
        swap d0
        sub.w d3,d0
        add.w d5,d0
        move.w d5,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner_0
        move.w a1,(a3)+
        bra.s @partner_0
@sized_0:
        move.w obX(a1),d2
        move.w obY(a1),d3
        btst #16,d2
        bne.s @partner_0
        move.w a0,d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner_0
        move.l a6,d0
        swap d0
        sub.w d3,d0
        add.w d5,d0
        move.w d5,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner_0
        move.w a1,(a3)+
        clr.b (v_react_primary_onlyrings).w
@partner_0:
        move.w a2,d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @next_0
        move.w a6,d0
        sub.w d3,d0
        add.w d7,d0
        move.w d7,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @next_0
        move.w a1,(a4)+
@next_0:
        lea 74(a1),a1
@object_1:
        tst.b obRender(a1)
        bpl.w @next_1
        moveq #0,d2
        moveq #0,d0
        move.b obColType(a1),d0
        cmpi.b #$47,d0
        beq.s @ring_1
        tst.b d0
        bne.s @size_1
        cmpi.l #Spikes,(a1)
        bne.w @next_1
        moveq #4,d0
        moveq #1,d2
        swap d2
@size_1:
        andi.w #$3F,d0
        beq.w @next_1
        add.w d0,d0
        move.w @widths_1-2(pc,d0.w),d4
        add.w d0,d0
        move.w (a5,d0.w),d5
        move.w 2(a5,d0.w),d7
        bra.w @sized_1
@widths_1:
        incbin "artunc/MM Candidate Widths.bin"
@ring_1:
        moveq #MM_RingCandidateWidth,d4
        move.w 28(a5),d5
        move.w 30(a5),d7
        move.w obX(a1),d2
        move.w obY(a1),d3
        move.w a0,d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner_1
        move.l a6,d0
        swap d0
        sub.w d3,d0
        add.w d5,d0
        move.w d5,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner_1
        move.w a1,(a3)+
        bra.s @partner_1
@sized_1:
        move.w obX(a1),d2
        move.w obY(a1),d3
        btst #16,d2
        bne.s @partner_1
        move.w a0,d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner_1
        move.l a6,d0
        swap d0
        sub.w d3,d0
        add.w d5,d0
        move.w d5,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner_1
        move.w a1,(a3)+
        clr.b (v_react_primary_onlyrings).w
@partner_1:
        move.w a2,d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @next_1
        move.w a6,d0
        sub.w d3,d0
        add.w d7,d0
        move.w d7,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @next_1
        move.w a1,(a4)+
@next_1:
        lea 74(a1),a1
@object_2:
        tst.b obRender(a1)
        bpl.w @next_2
        moveq #0,d2
        moveq #0,d0
        move.b obColType(a1),d0
        cmpi.b #$47,d0
        beq.s @ring_2
        tst.b d0
        bne.s @size_2
        cmpi.l #Spikes,(a1)
        bne.w @next_2
        moveq #4,d0
        moveq #1,d2
        swap d2
@size_2:
        andi.w #$3F,d0
        beq.w @next_2
        add.w d0,d0
        move.w @widths_2-2(pc,d0.w),d4
        add.w d0,d0
        move.w (a5,d0.w),d5
        move.w 2(a5,d0.w),d7
        bra.w @sized_2
@widths_2:
        incbin "artunc/MM Candidate Widths.bin"
@ring_2:
        moveq #MM_RingCandidateWidth,d4
        move.w 28(a5),d5
        move.w 30(a5),d7
        move.w obX(a1),d2
        move.w obY(a1),d3
        move.w a0,d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner_2
        move.l a6,d0
        swap d0
        sub.w d3,d0
        add.w d5,d0
        move.w d5,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner_2
        move.w a1,(a3)+
        bra.s @partner_2
@sized_2:
        move.w obX(a1),d2
        move.w obY(a1),d3
        btst #16,d2
        bne.s @partner_2
        move.w a0,d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner_2
        move.l a6,d0
        swap d0
        sub.w d3,d0
        add.w d5,d0
        move.w d5,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner_2
        move.w a1,(a3)+
        clr.b (v_react_primary_onlyrings).w
@partner_2:
        move.w a2,d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @next_2
        move.w a6,d0
        sub.w d3,d0
        add.w d7,d0
        move.w d7,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @next_2
        move.w a1,(a4)+
@next_2:
        lea 74(a1),a1
@object_3:
        tst.b obRender(a1)
        bpl.w @next_3
        moveq #0,d2
        moveq #0,d0
        move.b obColType(a1),d0
        cmpi.b #$47,d0
        beq.s @ring_3
        tst.b d0
        bne.s @size_3
        cmpi.l #Spikes,(a1)
        bne.w @next_3
        moveq #4,d0
        moveq #1,d2
        swap d2
@size_3:
        andi.w #$3F,d0
        beq.w @next_3
        add.w d0,d0
        move.w @widths_3-2(pc,d0.w),d4
        add.w d0,d0
        move.w (a5,d0.w),d5
        move.w 2(a5,d0.w),d7
        bra.w @sized_3
@widths_3:
        incbin "artunc/MM Candidate Widths.bin"
@ring_3:
        moveq #MM_RingCandidateWidth,d4
        move.w 28(a5),d5
        move.w 30(a5),d7
        move.w obX(a1),d2
        move.w obY(a1),d3
        move.w a0,d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner_3
        move.l a6,d0
        swap d0
        sub.w d3,d0
        add.w d5,d0
        move.w d5,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner_3
        move.w a1,(a3)+
        bra.s @partner_3
@sized_3:
        move.w obX(a1),d2
        move.w obY(a1),d3
        btst #16,d2
        bne.s @partner_3
        move.w a0,d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner_3
        move.l a6,d0
        swap d0
        sub.w d3,d0
        add.w d5,d0
        move.w d5,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner_3
        move.w a1,(a3)+
        clr.b (v_react_primary_onlyrings).w
@partner_3:
        move.w a2,d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @next_3
        move.w a6,d0
        sub.w d3,d0
        add.w d7,d0
        move.w d7,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @next_3
        move.w a1,(a4)+
@next_3:
        lea 74(a1),a1
        dbf d6,loop
        move.w a3,d0
        subi.w #(v_react_primary+2)&$FFFF,d0
        lsr.w #1,d0
        move.w d0,(v_react_primary).w
        move.w a4,d0
        subi.w #(v_react_partner+2)&$FFFF,d0
        lsr.w #1,d0
        move.w d0,(v_react_partner).w
        movem.l (sp)+,a0/a2/a6
        rts
