; Sonic 1 giant-ring artwork on the 32X; ordinary ring art is the native fallback.
; Chaotix bonus entrances always exist, regardless of rings or emeralds.
GiantReward:
        tst.b obRoutine(a0)
        bne.s @active
        moveq #0,d0
        move.b obRespawnNo(a0),d0
        beq.s @init
        lea (v_objstate).w,a2
        btst #0,2(a2,d0.w)
        bne.w @delete
@init:
        move.b #2,obRoutine(a0)
        move.l #Map_GiantReward,obMap(a0)
        move.w #$27B2,obGfx(a0)
        move.b #$44,obRender(a0)
        move.w #2*$80,obPriority(a0)
        move.b #64,obActWid(a0)
        move.b #20,obWidth(a0)
        move.b #28,obHeight(a0)
@active:
        move.b (v_vbla_count+3).w,d0
        lsr.b #3,d0
        andi.b #3,d0
        move.b d0,obFrame(a0)
        lea (v_player).w,a1
        jsr (SSZ_Touch).l
        bcs.s @collect
        btst #0,(v_playermode+1).w
        beq.s @display
        lea (v_tails).w,a1
        jsr (SSZ_Touch).l
        bcs.s @collect
@display:
        jmp (RememberState).l
@collect:
        ; Reuse normal ring/life threshold handling once, rather than sending
        ; fifty sound commands or performing a special-stage transaction.
        addi.w #49,(v_rings).w
        jsr (CollectRing).l
        sfx sfx_GiantRing,0,0,0
        moveq #0,d0
        move.b obRespawnNo(a0),d0
        beq.s @delete
        lea (v_objstate).w,a2
        bset #0,2(a2,d0.w)
@delete:
        jmp (DeleteObject).l

; Native fallback uses the existing ring tiles; the 32X dispatch retains all
; four original Sonic 1 giant-ring maps without allocating native tile memory.
Map_GiantReward:
        dc.w @ring-Map_GiantReward,@ring-Map_GiantReward,@ring-Map_GiantReward,@ring-Map_GiantReward
@ring:  dc.b 1,-8,5,0,0,-8
        even
