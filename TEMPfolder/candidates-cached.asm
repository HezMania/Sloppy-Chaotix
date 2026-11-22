Hybrid32X: equ 1
Revision: equ 1
        include "Constants.asm"
        include "Variables.asm"
React_CollisionSizes: equ $2273E
Spikes: equ $1A10A
        org $3FFE00
; Build once from the previous frame's render/collision state, matching the
; original player-before-objects execution order. A 32-pixel motion margin
; preserves ordinary movement; larger position changes use the legacy scan.
BuildCollisionCandidates:
        clr.w (v_react_primary).w
        clr.w (v_react_partner).w
        move.w (v_player+obX).w,(v_react_positions).w
        move.w (v_player+obY).w,(v_react_positions+2).w
        move.w (v_tails+obX).w,(v_react_positions+4).w
        move.w (v_tails+obY).w,(v_react_positions+6).w
        movea.l (v_react_positions).w,a0
        movea.l (v_react_positions+4).w,a2
        moveq #0,d0
        move.b (v_player+obHeight).w,d0
        swap d0
        move.b (v_tails+obHeight).w,d0
        movea.l d0,a6
        lea (v_lvlobjspace).w,a1
        lea (v_react_primary+2).w,a3
        lea (v_react_partner+2).w,a4
        lea (React_CollisionSizes-2).l,a5
        moveq #95,d6
@object:
        tst.b obRender(a1)
        bpl.w @next
        moveq #0,d7
        moveq #0,d0
        move.b obColType(a1),d0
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
        move.l a0,d0
        swap d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.w @partner
        move.l a6,d1
        swap d1
        add.w d5,d1
        move.w a0,d0
        sub.w d3,d0
        add.w d1,d0
        add.w d1,d1
        cmp.w d1,d0
        bhi.w @partner
        move.w a1,(a3)+
        addq.w #1,(v_react_primary).w
@partner:
        move.l a2,d0
        swap d0
        sub.w d2,d0
        add.w d4,d0
        move.w d4,d1
        add.w d1,d1
        cmp.w d1,d0
        bhi.w @next
        move.w a6,d1
        add.w d5,d1
        move.w a2,d0
        sub.w d3,d0
        add.w d1,d0
        add.w d1,d1
        cmp.w d1,d0
        bhi.w @next
        move.w a1,(a4)+
        addq.w #1,(v_react_partner).w
@next:
        lea object_size(a1),a1
        dbf d6,@object
        rts
