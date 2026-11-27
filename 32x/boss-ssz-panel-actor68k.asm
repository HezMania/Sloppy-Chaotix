; Steady original SSZ panel: source state0206 is purely visual after init4.
; Every unusual/manual mutation returns permanently to the generic controller.
CB_SSZPanelActor:
 cmpi.b #3,(v_egg_encounter).w
 bne.w @fallback
 tst.w (v_debuguse).w
 bne.w @fallback
 cmpi.w #$110,8+6(a0)
 bne.w @fallback
 cmpi.w #$206,8+$24(a0)
 bne.w @fallback
 cmpi.w #$8080,8+4(a0)
 bne.w @fallback
 movem.l d7/a0/a6,-(sp)
 lea 8(a0),a6
 tst.b (CB_FrameSynced).w
 bne.s @proxiesReady
 jsr (CB_SyncCamera).l
 jsr (CB_SyncPlayers).l
 st (CB_FrameSynced).w
@proxiesReady:
 ; Match generic dispatcher scratch outputs as well as its retained caches.
 lea (CB_loc_8B4082).l,a1
 moveq #0,d0
 move.w 8(a6),d0
 sub.w (v_screenposx).w,d0
 move.w d0,$14(a6)
 move.w $C(a6),d0
 sub.w (v_screenposy).w,d0
 move.w d0,$16(a6)
 ; Match CB_Queue's retail order: priority80 maps to1800. ADD retains
 ; the dispatcher's upper-zero/X-clear ABI for the specialized panel path.
 move.l #$C00,d3
 add.w d3,d3
 jsr (CB_QueueSSZPanel).l
 movem.l (sp)+,d7/a0/a6
 rts
@fallback:
 move.l #CB_Actor,(a0)
 jmp (CB_Actor).l
