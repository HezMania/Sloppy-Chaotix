; Normal MM lists retain the shared bounds/order and cached actor heights.
; Protected pairs defer ring lists with count $FFFF. Only-ring primary contact
; remains inert; any active/mixed response falls back to the exact full scan.
        include "_inc/MM Candidate Flags.asm"
        if MM_CandidateSizesCached
MM_BuildCollisionCandidates:
        movem.l a0/a2/a6,-(sp)
        move.b #1,(v_react_primary_onlyrings).w
        bsr.w MM_RefreshCandidateSizes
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
        cmpi.w #90,(v_player+flashtime).w
        blo.w MM_NormalCandidateLoop
        tst.w (v_tails+flashtime).w
        bne.w MM_DeferredCandidateLoop
MM_DeferRingCandidates: set 0
MM_NormalCandidateLoop:
MM_NormalCandidate0:
        include "_inc/MM Candidate Body.asm"
MM_NormalCandidate1:
        include "_inc/MM Candidate Body.asm"
MM_NormalCandidate2:
        include "_inc/MM Candidate Body.asm"
MM_NormalCandidate3:
        include "_inc/MM Candidate Body.asm"
        dbf d6,MM_NormalCandidateLoop
        move.w a3,d0
        subi.w #(v_react_primary+2)&$FFFF,d0
        lsr.w #1,d0
        move.w d0,(v_react_primary).w
        move.w a4,d0
        subi.w #(v_react_partner+2)&$FFFF,d0
        lsr.w #1,d0
        move.w d0,(v_react_partner).w
        bra.w MM_CandidateReturn
MM_DeferRingCandidates: set 1
MM_DeferredCandidateLoop:
MM_DeferredCandidate0:
        include "_inc/MM Candidate Body.asm"
MM_DeferredCandidate1:
        include "_inc/MM Candidate Body.asm"
MM_DeferredCandidate2:
        include "_inc/MM Candidate Body.asm"
MM_DeferredCandidate3:
        include "_inc/MM Candidate Body.asm"
        dbf d6,MM_DeferredCandidateLoop
        move.w #$FFFF,(v_react_primary).w
        move.w #$FFFF,(v_react_partner).w
MM_CandidateReturn:
        movem.l (sp)+,a0/a2/a6
        rts
MM_RefreshCandidateSizes:
        moveq #0,d0
        move.b (v_player+obHeight).w,d0
        lsl.w #8,d0
        move.b (v_tails+obHeight).w,d0
        tst.b (v_mm_candidate_valid).w
        beq.s @rebuild
        cmp.w (v_mm_candidate_key).w,d0
        beq.s @done
@rebuild:
        move.w d0,(v_mm_candidate_key).w
        moveq #0,d2
        move.b (v_player+obHeight).w,d2
        moveq #0,d3
        move.b (v_tails+obHeight).w,d3
        lea (React_CollisionSizes).l,a0
        lea (v_mm_candidate_sizes).w,a1
        move.w #MM_CollisionShapeCount-1,d1
@shape:
        moveq #0,d0
        move.b 1(a0),d0
        addi.w #32,d0
        move.w d0,d4
        add.w d2,d4
        move.w d4,(a1)+
        add.w d3,d0
        move.w d0,(a1)+
        addq.w #2,a0
        dbf d1,@shape
        move.b #1,(v_mm_candidate_valid).w
@done:
        rts
        else
MM_BuildCollisionCandidates:
        jmp (BuildCollisionCandidatesNormal).l
        endc
