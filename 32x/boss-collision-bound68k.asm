; New-boss-only normal traversal. Ordinary ExecuteObjects retains its original
; hot loop. MOVEM.W records D7 without changing a callback's incoming CCR/X.
CB_ExecuteObjectsBounded:
 move.w #-1,(CB_CollisionRemaining).w
 tst.w (v_debuguse).w
 bne.w @fallback
 cmpi.b #6,(v_player+obRoutine).w
 bhs.w @fallback
 cmpi.b #7,(v_egg_encounter).w
 bhi.w @fallback
 cmpi.b #id_BBZ,(v_zone).w
 bne.s @wallReady
 clr.b (v_bbz_effects+6).w
@wallReady:
 lea (v_objspace).w,a0
 moveq #object_count-1,d7
@run:
 move.l (a0),d0
 beq.s @next0
 movem.w d7,(CB_CollisionRemaining).w
 movea.l d0,a1
 jsr (a1)
@next0:
 lea object_size(a0),a0
 subq.w #1,d7
 move.l (a0),d0
 beq.s @next1
 movem.w d7,(CB_CollisionRemaining).w
 movea.l d0,a1
 jsr (a1)
@next1:
 lea object_size(a0),a0
 subq.w #1,d7
 move.l (a0),d0
 beq.s @next2
 movem.w d7,(CB_CollisionRemaining).w
 movea.l d0,a1
 jsr (a1)
@next2:
 lea object_size(a0),a0
 subq.w #1,d7
 move.l (a0),d0
 beq.s @next3
 movem.w d7,(CB_CollisionRemaining).w
 movea.l d0,a1
 jsr (a1)
@next3:
 lea object_size(a0),a0
 dbf d7,@run
 jmp (CB_EndFrame).l
@fallback:
 jmp (ExecuteObjectsLegacy).l
