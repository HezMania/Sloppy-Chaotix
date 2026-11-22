; One of four consecutive slots. The caller gives each copy its own label scope.
        tst.b obRender(a1)
        bpl.w @next
        moveq #0,d2
        moveq #0,d0
        move.b obColType(a1),d0
        cmpi.b #$47,d0
        beq.s @ring
        tst.b d0
        bne.s @size
        cmpi.l #Spikes,(a1)
        bne.w @next
        moveq #4,d0
        moveq #1,d2
        swap d2
@size:
        andi.w #$3F,d0
        beq.w @next
        add.w d0,d0
        move.w @widths-2(pc,d0.w),d4
        add.w d0,d0
        move.w (a5,d0.w),d5
        move.w 2(a5,d0.w),d7
        bra.w @sized
@widths:
        incbin "artunc/MM Candidate Widths.bin"
@ring:
        tst.l d6
        bpl.s @ringBounds
        ; Conservative broad phase during pickup protection. Exact contact
        ; checks still filter every ring if the timer expires or is cleared.
        move.w a1,(a3)+
        move.w a1,(a4)+
        bra.w @next
@ringBounds:
        if MM_RingCandidateWidth<=127
        moveq #MM_RingCandidateWidth,d4
        else
        move.w #MM_RingCandidateWidth,d4
        endc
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
        bhi.s @partner
        move.l a6,d0
        swap d0
        sub.w d3,d0
        add.w d5,d0
        move.w d5,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner
        move.w a1,(a3)+
        bra.s @partner
@sized:
        move.w obX(a1),d2
        move.w obY(a1),d3
        btst #16,d2
        bne.s @partner
        move.w a0,d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner
        move.l a6,d0
        swap d0
        sub.w d3,d0
        add.w d5,d0
        move.w d5,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @partner
        move.w a1,(a3)+
        clr.b (v_react_primary_onlyrings).w
@partner:
        move.w a2,d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @next
        move.w a6,d0
        sub.w d3,d0
        add.w d7,d0
        move.w d7,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.s @next
        move.w a1,(a4)+
@next:
        lea object_size(a1),a1
