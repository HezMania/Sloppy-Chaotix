; Build once from the previous frame's render/collision state, matching the
; original player-before-objects execution order. A 32-pixel motion margin
; preserves ordinary movement; larger position changes use the legacy scan.
; Cache immutable actor coordinates; retain caller address registers. Counts
; are derived from the completed lists, avoiding a RAM increment per contact.
BuildActorCollisionLists: macro classifyRings
        movem.l a0/a2/a6,-(sp)
        movea.w (v_player+obX).w,a0
        movea.w (v_tails+obX).w,a2
        movea.w (v_player+obY).w,a6
        move.w (v_player+obX).w,(v_react_positions).w
        move.w (v_player+obY).w,(v_react_positions+2).w
        move.w (v_tails+obX).w,(v_react_positions+4).w
        move.w (v_tails+obY).w,(v_react_positions+6).w
        lea (v_lvlobjspace).w,a1
        lea (v_react_primary+2).w,a3
        lea (v_react_partner+2).w,a4
        lea (React_CollisionSizes-2).l,a5
        ; Protected actors may use a conservative visible-ring candidate list.
        ; The exact response routine remains authoritative after timer changes.
        if classifyRings
        cmpi.w #90,(v_player+flashtime).w
        blo.s @candidateFlagsReady
        tst.w (v_tails+flashtime).w
        beq.s @candidateFlagsReady
        bset #31,d6
@candidateFlagsReady:
        endc
@object:
        tst.b obRender(a1)
        bpl.w @next
        moveq #0,d7
        moveq #0,d0
        move.b obColType(a1),d0
        if classifyRings
        tst.l d6
        bpl.s @candidateTypeReady
        cmpi.b #$47,d0
        bne.s @candidateTypeReady
        move.w a1,(a3)+
        move.w a1,(a4)+
        bra.w @next
@candidateTypeReady:
        tst.b d0
        endc
        bne.s @size
        cmpi.l #Spikes,(a1)
        bne.w @next
        moveq #$04,d0
        moveq #1,d7
@size:
        andi.w #$3F,d0
        beq.w @next
        add.w d0,d0
        moveq #0,d4
        moveq #0,d5
        move.b (a5,d0.w),d4
        move.b 1(a5,d0.w),d5
        move.w obX(a1),d2
        move.w obY(a1),d3
        ; Expand the shared motion margin once per object. Each actor test is
        ; inlined so busy ring bursts do not pay two BSR/RTS pairs per ring.
        addi.w #40,d4
        addi.w #32,d5
        tst.b d7
        bne.w @partner
        move.w a0,d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.w @partner
        moveq #0,d1
        move.b (v_player+obHeight).w,d1
        add.w d5,d1
        move.w a6,d0
        sub.w d3,d0
        add.w d1,d0
        add.w d1,d1
        cmp.w d1,d0
        bhi.w @partner
        move.w a1,(a3)+
        if classifyRings
        cmpi.b #$47,obColType(a1)
        beq.s @primaryRing
        clr.b (v_react_primary_onlyrings).w
@primaryRing:
        endc
@partner:
        move.w a2,d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.w @next
        moveq #0,d1
        move.b (v_tails+obHeight).w,d1
        add.w d5,d1
        move.w (v_tails+obY).w,d0
        sub.w d3,d0
        add.w d1,d0
        add.w d1,d1
        cmp.w d1,d0
        bhi.w @next
        move.w a1,(a4)+
@next:
        lea object_size(a1),a1
        dbf d6,@object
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
        endm

BuildCollisionCandidates:
        ; Standalone source bosses use the same exact-response-safe protected
        ; ring lists as AA/World. Egg1 retains its MM-specific candidate path.
        cmpi.b #2,(v_egg_encounter).w
        bhs.w BuildCollisionCandidatesSourceBoss
        ; Legacy spring launches may overlap a full protected ring burst.
        ; Reuse the exact-response-safe ring list already used by AA/World.
        tst.b (v_zone).w
        beq.w BuildCollisionCandidatesAA
        clr.b (v_react_primary_onlyrings).w
        cmpi.b #id_CTZ,(v_zone).w
        bhs.w BuildCollisionCandidatesLateZones
        cmpi.b #id_AA,(v_zone).w
        bhs.w BuildCollisionCandidatesChaotix
BuildCollisionCandidatesNormal:
        moveq #95,d6
        BuildActorCollisionLists 0
BuildCollisionCandidatesChaotix:
        beq.s BuildCollisionCandidatesAA
        jmp (MM_BuildCollisionCandidates).l
BuildCollisionCandidatesAA:
        moveq #95,d6
BuildCollisionCandidatesAACommon:
        move.b #1,(v_react_primary_onlyrings).w
        BuildActorCollisionLists 1

BuildCollisionCandidatesLateZones:
        cmpi.b #id_WORLD,(v_zone).w
        beq.w BuildCollisionCandidatesAA ; Protected-ring rules without MM size-cache RAM.
        bra.w BuildCollisionCandidatesNormal

; Only a completed normal source-boss object pass supplies a bound. Empty native
; slots are visibility-clear after level initialization/full74-byte deletion;
; late OPL allocations write Render0..3 and cannot enter this frame's list.
BuildCollisionCandidatesSourceBoss:
        moveq #95,d6
        cmpi.b #7,(v_egg_encounter).w
        bhi.s @full
        cmpi.b #id_Level,(v_gamemode).w
        bne.s @full
        tst.w (v_debuguse).w
        bne.s @full
        cmpi.b #6,(v_player+obRoutine).w
        bhs.s @full
        tst.w (f_restart).w
        bne.s @full
        move.w (CB_CollisionRemaining).w,d0
        cmpi.w #95,d0
        bhi.s @full
        sub.w d0,d6
@full:
        bsr.w BuildCollisionCandidatesAACommon
        ; The original96-slot builder exposes its final A1 to callers.
        lea (v_objspace_end).w,a1
        rts
