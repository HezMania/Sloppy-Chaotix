; Chaotix zone bosses: source records at +8 in ordinary native 74-byte slots.
; Shared work is encounter-exclusive with Egg Barrier. Original globals retain
; all128bytes; adapterfieldsA240..A27F. Proxies A280..A2FF are initialized after
; transition tilemap work and never used as rendering/terrain scratch in play.
CB_Work: equ EB_Work
CB_CameraProxy: equ $FFFFA340
CB_BGCameraProxy: equ $FFFFA380
CB_VScrollRAM: equ $FFFF9C00
CB_SourceChunksScratch: equ $FFFF6000
CB_PlayerProxy: equ $FFFFA280
CB_PartnerProxy: equ $FFFFA2C0
CB_NativePlayer: equ $FFFFA240
CB_NativePartner: equ $FFFFA242
CB_SceneFlags: equ $FFFFA244
CB_LinkFlags: equ $FFFFA245
CB_SourceBGArt: equ $FFFFA246
CB_PoolHead: equ $FFFFA248
CB_MDFadeState: equ $FFFFA24A
CB_IntroBridgeCounter: equ $FFFFA24D
CB_RasterCallback: equ $FFFFA250
CB_EndingFlags: equ $FFFFA25E
CB_PlayerPointer: equ $FFFFA258
CB_PartnerPointer: equ $FFFFA25A
CB_Tail: equ $FFFFA25C
CB_Dispatch:
 dc.l CB_off_8B27E6,CB_off_8B3E2C,CB_off_8B4B98,CB_off_8B639C,CB_off_8BA896

ChaotixBoss:
 movem.l d0-d2/a1,-(sp)
 lea (v_lvlobjspace).w,a1
 moveq #95,d2
@existing:
 cmpi.l #CB_Actor,(a1)
 beq.s @recognizedActor
 cmpi.l #CB_SSZPanelActor,(a1)
 bne.s @next
@recognizedActor:
 cmpi.b #7,(v_egg_encounter).w
 bne.s @ordinaryRoot
 cmpi.w #$10,8+6(a1)
 beq.w @duplicate
@ordinaryRoot:
 tst.b 8+$24(a1)
 beq.w @duplicate
@next:
 lea object_size(a1),a1
 dbf d2,@existing
 lea (CB_Work).w,a1
 moveq #31,d0
@clear: clr.l (a1)+
 dbf d0,@clear
 lea (CB_CameraProxy).w,a1
 moveq #31,d0
@clearCamera: clr.l (a1)+
 dbf d0,@clearCamera
 lea (CB_NativePlayer).w,a1
 moveq #47,d0
@clearProxies: clr.l (a1)+
 dbf d0,@clearProxies
 move.b obRespawnNo(a0),(CB_PlacementIndex).w
 move.b #6,(CB_IntroBridgeCounter).w ; standalone fight begins after retail bridge-collapse intro
 cmpi.b #5,(v_egg_encounter).w
 bne.s @introReady
 move.w #CB_BGCameraProxy,(CB_Work+$18).w ; deleted retail intro actor has a zero opening timer
@introReady:
 move.w #612,(CB_SourceBGArt).w
 jsr (CB_ResetPalette).l
 bsr.w CB_InitCameraMetadata
 move.w #CB_PlayerProxy,(CB_PlayerPointer).w
 move.w #CB_PartnerProxy,(CB_PartnerPointer).w
 move.w #v_player,(CB_NativePlayer).w
 move.w #v_tails,(CB_NativePartner).w
 move.b #1,(f_lockscreen).w
 jsr (ClearPLC).l
 cmpi.b #2,(v_egg_encounter).w
 bne.s @bridgeReady
 jsr (CB_BBZ_SpawnBridge).l
@bridgeReady:
 cmpi.b #4,(v_egg_encounter).w
 bne.s @powerReady
 bset #0,(v_aa_effects+12).w
@powerReady:
 move.l #CB_Actor,(a0)
 lea 8(a0),a1
 move.w a1,(CB_Tail).w
 move.w a1,(CB_PoolHead).w
 move.w #$110,6(a1)
 cmpi.b #6,(v_egg_encounter).w
 blo.s @initialized
 movem.l d0-d7/a0-a6,-(sp)
 lea 8(a0),a6
 jsr (CB_EndgameInit).l
 movem.l (sp)+,d0-d7/a0-a6
@initialized:
 movem.l (sp)+,d0-d2/a1
 bra.s CB_Actor
@duplicate:
 movem.l (sp)+,d0-d2/a1
 jmp (DeleteObject).l

CB_Actor:
 movem.l d7/a0/a6,-(sp)
 lea 8(a0),a6
 tst.b (CB_FrameSynced).w
 bne.s @proxiesReady
 bsr.w CB_SyncCamera
 bsr.w CB_SyncPlayers
 st (CB_FrameSynced).w
@proxiesReady:
 cmpi.b #7,(v_egg_encounter).w
 bne.s @zoneActor
 cmpi.w #$10,6(a6)
 beq.s @kaiController
 cmpi.w #$80,6(a6)
 beq.s @kaiField
 cmpi.w #$2000,6(a6)
 beq.s @kaiFlash
 move.w 6(a6),d0
 andi.w #$FF00,d0
 cmpi.w #$1C00,d0
 beq.s @kaiChild
 bra.w @effect
@kaiController:
 jsr (CB_KaiController).l
 bra.s @commit
@kaiField:
 jsr (CB_KaiField).l
 bra.s @commit
@kaiChild:
 jsr (CB_KaiChild).l
 bra.s @commit
@kaiFlash:
 jsr (CB_KaiFlashActor).l
 bra.s @commit
@zoneActor:
 cmpi.w #$110,6(a6)
 bne.w @effect
 moveq #0,d0
 move.b (v_egg_encounter).w,d0
 subi.w #2,d0
 cmpi.w #5,d0
 bhi.s @done
 cmpi.w #4,d0
 blo.s @index
 moveq #4,d0
@index:
 lsl.w #2,d0
 lea CB_Dispatch(pc),a1
 movea.l (a1,d0.w),a1
 moveq #0,d0
 move.b $24(a6),d0
 adda.w d0,a1
 adda.w (a1),a1
 jsr (a1)
@commit:
 lea -8(a6),a0
 tst.l (a0)
 beq.s @done
 move.w 8(a6),d0
 sub.w (v_screenposx).w,d0
 move.w d0,$14(a6)
 move.w $C(a6),d0
 sub.w (v_screenposy).w,d0
 move.w d0,$16(a6)
 jsr (CB_Queue).l
@done:
 movem.l (sp)+,d7/a0/a6
 rts
@effect:
 ; Source $114 explosion children use the engine's existing 32X explosion.
 move.w 8(a6),d2
 move.w $C(a6),d3
 bsr.w CB_Delete
 move.w d2,obX(a0)
 move.w d3,obY(a0)
 move.l #ExplosionItem,(a0)
 move.b #2,obRoutine(a0)
 bra.s @done

; Source actors share the same original-format player/camera records, as in
; Chaotix. Native players run first; publish their final source changes once
; after the object pass instead of copying both actors for every boss piece.
CB_EndFrame:
 tst.b (CB_FrameSynced).w
 beq.s @done
 clr.b (CB_FrameSynced).w
 jsr (BPN_ServiceReady).l
 bsr.w CB_CommitCamera
 bsr.w CB_CommitPlayers
 ; Coalesce original source updates, then publish the final colors this frame.
 jmp (CB_FlushPalette).l
@done:rts

CB_Allocate:
 movem.l d1-d3/a1,-(sp)
 jsr (FindFreeObj).l
 bne.s @full
 move.l #CB_Actor,(a1)
 lea 8(a1),a0
 movea.w (CB_Tail).w,a1
 move.w a0,(a1)
 move.w a1,2(a0)
 move.w a0,(CB_Tail).w
 moveq #0,d0
 movem.l (sp)+,d1-d3/a1
 rts
@full:
 moveq #-1,d0
 movem.l (sp)+,d1-d3/a1
 tst.l d0
 rts
CB_Delete:
 movem.l d0-d1/a0-a1,-(sp)
 move.w (a6),d0
 beq.s @tail
 movea.w d0,a1
 move.w 2(a6),2(a1)
@tail:
 cmpa.w (CB_Tail).w,a6
 bne.s @previous
 move.w 2(a6),(CB_Tail).w
@previous:
 move.w 2(a6),d1
 beq.s @head
 movea.w d1,a1
 move.w d0,(a1)
 bra.s @clear
@head:
 move.w d0,(CB_PoolHead).w
@clear:
 lea -8(a6),a0
 jsr (DeleteObject).l
 movem.l (sp)+,d0-d1/a0-a1
 rts
CB_FreeCount: jmp (EB_FreeCount).l
CB_Move: jmp (EB_Move).l
CB_Sine: jmp (EB_Sine).l
CB_Animate: jmp (CB_sub_9D1F6C).l
CB_PointOverlap: jmp (CB_sub_9D1FF2).l
CB_Finish: jmp (EB_Finish).l

; Import one native actor into the source proxy. A0=proxy, A1=native actor.
; Native collision uses fewer than192 chunks in either endgame arena.
; Source chunk IDs remain distinct in the otherwise unused upper chunk RAM;
; source destructible scenery writes this copy, never the cartridge ROM.
CB_InitCameraMetadata:
 movem.l d0-d7/a0-a6,-(sp)
 lea (CB_CameraProxy).w,a2
 move.w #$4000,$18(a2)
 move.w #3,$1A(a2)
 move.w #$104,$1E(a2) ; retail InitStageCamera default full-plane mode
 cmpi.b #6,(v_egg_encounter).w
 beq.s @selector
 cmpi.b #7,(v_egg_encounter).w
 bne.s @done
 move.w #$7FF,4(a2)
 move.b #4,6(a2)
 move.w #$7FF,$14(a2)
 move.l #CB_Kai_SourceLayout,$20(a2)
 move.l #CB_Kai_SourceBlocks,$28(a2)
 lea (CB_Kai_SourceChunks).l,a0
  bra.s @copy
@selector:
 move.w #$1FFF,4(a2)
 move.b #6,6(a2)
 move.w #$3FF,$14(a2)
 move.l #CB_Selector_SourceLayout,$20(a2)
 move.l #CB_Selector_SourceBlocks,$28(a2)
 lea (CB_Selector_SourceChunks).l,a0
 @copy:
 lea (CB_SourceChunksScratch).l,a1
 move.l a1,$24(a2)
 jsr (KosDec).l
@done:
 movem.l (sp)+,d0-d7/a0-a6
 rts

CB_WriteSourceBlock:
 move.w d7,(a0,d1.w)
 movem.l d0-d6/a1-a3,-(sp)
 cmpi.b #6,(v_egg_encounter).w
 beq.s @selector
 cmpi.b #7,(v_egg_encounter).w
 bne.s @done
 lea (CB_Kai_ChunkRemap).l,a1
 lea (CB_Kai_BlockRemap).l,a2
 bra.s @map
@selector:
 lea (CB_Selector_ChunkRemap).l,a1
 lea (CB_Selector_BlockRemap).l,a2
@map:
 move.w d1,d2
 lsr.w #7,d2
 add.w d2,d2
 if Hybrid32X
 jsr (Mars_MapA1).l
 endc
 move.w (a1,d2.w),d2
 bmi.s @done
 lsl.w #7,d2
 moveq #$7F,d3
 and.w d1,d3
 add.w d2,d3
 move.w d7,d4
 andi.w #$3FF,d4
 add.w d4,d4
 if Hybrid32X
 jsr (Mars_MapA2).l
 endc
 move.w (a2,d4.w),d4
 bmi.s @done
 move.w d7,d5
 andi.w #$C00,d5
 or.w d5,d4
 move.w d7,d6
 andi.w #$C000,d6
 lsr.w #2,d6
 or.w d6,d4
 move.w d7,d0
 andi.w #$3000,d0
 lsl.w #2,d0
 or.w d0,d4
 lea (v_128x128).l,a3
 move.w d4,(a3,d3.w)
@done:
 movem.l (sp)+,d0-d6/a1-a3
 tst.w d7
 rts

; Call from the native VBlank while VDP access belongs to the 68000.
CB_RunRaster:
 cmpi.b #2,(v_egg_encounter).w
 blo.s @done
 move.l (CB_RasterCallback).w,d0
 beq.s @done
 movea.l d0,a0
 cmpi.w #$4D44,(CBMD_Active).l
 bne.s @legacy
 jmp (CBMD_SourceRaster).l
@legacy:
 jsr (a0)
@done:rts
CB_SyncCamera:
 cmpi.b #7,(v_egg_encounter).w
 beq.s @limits
 move.w (v_screenposx).w,(CB_CameraProxy).w
 move.w (v_screenposy).w,(CB_CameraProxy+$10).w
@limits:
 move.w (v_limitright2).w,(CB_CameraProxy+8).w
 move.w (v_limitleft2).w,(CB_CameraProxy+$A).w
 move.w (v_limitbtm2).w,(CB_CameraProxy+$C).w
 move.w (v_limittop2).w,(CB_CameraProxy+$E).w
 rts
CB_CommitCamera:
 cmpi.b #6,(v_egg_encounter).w
 bne.s @ordinaryCamera
 ; Retail's selector camera actor publishes an absolute Y in field32
 ; while flag3F bit2 owns the pan. Native grounded tracking never consumes
 ; that retail field, so bounds alone do not move it until a player jumps.
 move.w (CB_CameraProxy+$10).w,d0
 btst #2,(CB_CameraProxy+$3F).w
 beq.s @selectorClamp
 move.w (CB_CameraProxy+$32).w,d0
@selectorClamp:
 cmp.w (CB_CameraProxy+$E).w,d0
 bge.s @selectorBottom
 move.w (CB_CameraProxy+$E).w,d0
@selectorBottom:
 cmp.w (CB_CameraProxy+$C).w,d0
 ble.s @selectorYReady
 move.w (CB_CameraProxy+$C).w,d0
@selectorYReady:
 move.w d0,(CB_CameraProxy+$10).w
 ; DeformLayers must observe old -> source camera coordinates itself so
 ; normal frontier-row flags refresh the plane on both directions of a pan.
 bra.s @limits
@ordinaryCamera:
 cmpi.b #7,(v_egg_encounter).w
 beq.s @limits
 move.w (CB_CameraProxy).w,(v_screenposx).w
 move.w (CB_CameraProxy+$10).w,(v_screenposy).w
@limits:
 ; Original camera fields are authoritative bounds. Keep native target/current
 ; limits paired so DynamicLevelEvents cannot undo the source camera animation.
 move.w (CB_CameraProxy+8).w,(v_limitright1).w
 move.w (CB_CameraProxy+8).w,(v_limitright2).w
 move.w (CB_CameraProxy+$A).w,(v_limitleft1).w
 move.w (CB_CameraProxy+$A).w,(v_limitleft2).w
 move.w (CB_CameraProxy+$C).w,(v_limitbtm1).w
 move.w (CB_CameraProxy+$C).w,(v_limitbtm2).w
 move.w (CB_CameraProxy+$E).w,(v_limittop1).w
 move.w (CB_CameraProxy+$E).w,(v_limittop2).w
 rts
CB_SyncOne:
 move.l obX(a1),8(a0)
 move.l obY(a1),$C(a0)
 move.w obVelX(a1),d0
 ext.l d0
 asl.l #8,d0
 move.l d0,$18(a0)
 move.w obVelY(a1),d0
 ext.l d0
 asl.l #8,d0
 move.l d0,$1C(a0)
 move.b obWidth(a1),$22(a0)
 move.b obHeight(a1),$23(a0)
 move.w #$8080,4(a0)
 clr.b $24(a0)
 clr.b $25(a0)
 move.w flashtime(a1),$30(a0)
 move.w invtime(a1),$32(a0)
 move.w a0,$3A(a0)
 move.b #2,7(a0)
 btst #1,obStatus(a1)
 beq.s @grounded
 move.b #4,7(a0)
 bra.s @animation
@grounded:
 bset #0,$25(a0)
@animation:
 cmpi.b #id_Roll,obAnim(a1)
 bne.s @hurt
 bset #4,$25(a0)
 move.b #6,7(a0)
@hurt:
 btst #0,obStatus(a1)
 beq.s @control
 bset #3,$25(a0)
@control:
 ; Retail routineE releases on the next player update unless its captor
 ; reasserts the hold. Feeding the old native lock back here makes it sticky.
@routine:
 cmpi.b #4,obRoutine(a1)
 blo.s @present
 move.b #$14,7(a0)
 bset #5,5(a0)
@present:
 tst.l (a1)
 bne.s @done
 bset #5,5(a0)
 move.w #$8000,8(a0)
 move.w #$8000,$C(a0)
@done:rts
CB_SyncPlayers:
 movem.l d0/a0-a1,-(sp)
 clr.b (CB_LinkFlags).w
 tst.l (v_tails).w
 beq.s @primary
 ; BBZ's claw must retreat empty while a follower is dying. The native
 ; death object remains allocated until its removal; it is not a prize.
 ; Hurt/recovering followers retain the original link and capture behavior.
 cmpi.b #2,(v_egg_encounter).w
 bne.s @partnerAvailable
 cmpi.b #6,(v_tails+obRoutine).w
 bhs.s @primary
@partnerAvailable:
 bset #0,(CB_LinkFlags).w
@primary:
 lea (CB_PlayerProxy).w,a0
 movea.w (CB_NativePlayer).w,a1
 bsr.w CB_SyncOne
 lea (CB_PartnerProxy).w,a0
 movea.w (CB_NativePartner).w,a1
 bsr.w CB_SyncOne
 movem.l (sp)+,d0/a0-a1
 rts
CB_CommitOne:
 tst.l (a1)
 beq.s @done
 cmpi.b #4,obRoutine(a1)
 bhs.s @done
 btst #0,$25(a0)
 beq.s @airborne
 bclr #1,obStatus(a1)
 bra.s @control
@airborne:
 bset #1,obStatus(a1)
@control:
 clr.b $33(a1)
 cmpi.b #$E,7(a0)
 bne.s @positions
 move.b #1,$33(a1)
@positions:
 move.l 8(a0),obX(a1)
 move.l $C(a0),obY(a1)
 move.l $18(a0),d0
 asr.l #8,d0
 move.w d0,obVelX(a1)
 move.l $1C(a0),d0
 asr.l #8,d0
 move.w d0,obVelY(a1)
@done:rts
CB_CommitPlayers:
 movem.l d0/a0-a1,-(sp)
 lea (CB_PlayerProxy).w,a0
 movea.w (CB_NativePlayer).w,a1
 bsr.w CB_CommitOne
 lea (CB_PartnerProxy).w,a0
 movea.w (CB_NativePartner).w,a1
 bsr.w CB_CommitOne
 movem.l (sp)+,d0/a0-a1
 rts
CB_ProxyToNative:
 movea.w (CB_NativePlayer).w,a1
 cmpa.w #CB_PlayerProxy,a0
 beq.s @done
 movea.w (CB_NativePartner).w,a1
@done:rts
CB_Hurt:
 ; Rejected contacts must still commit pending source movement, but need not
 ; save all fifteen registers. The commit helper preserves its own scratch.
 move.l a1,-(sp)
 bsr.w CB_CommitPlayers
 bsr.w CB_ProxyToNative
 tst.l (a1)
 beq.s @rejected
 cmpi.b #4,obRoutine(a1)
 bhs.s @rejected
 tst.w flashtime(a1)
 bne.s @rejected
 tst.b (v_invinc).w
 bne.s @rejected
 movea.l (sp)+,a1
 movem.l d0-d7/a0-a6,-(sp)
 bsr.w CB_ProxyToNative
 movea.l a0,a3
 movea.l a1,a0
 tst.b (v_invinc).w ; same successful pre-hurt condition codes as before
 lea -8(a6),a2
 jsr (HurtSonic).l
 movea.l a0,a1
 movea.l a3,a0
 bsr.w CB_SyncOne
 bsr.w CB_SyncPlayers ; a death may promote the partner into the leader slot
 movem.l (sp)+,d0-d7/a0-a6
 rts
@rejected:
 movea.l (sp)+,a1
 rts
CB_ShiftPlayer:
 add.l d0,8(a0)
 add.l d1,$C(a0)
 move.w sr,-(sp)
 cmpi.b #3,(v_egg_encounter).w
 bne.s @restore
 tst.l d0
 beq.s @restore
 btst #5,5(a0)
 bne.s @restore
 ; The original conveyor runs after native player movement. Keep its carry
 ; inside the same bounds as Sonic_LevelBound, so an outward carry cannot
 ; make that routine erase inward acceleration on the following frame.
 move.l d2,-(sp)
 moveq #0,d2
 move.w (v_limitleft2).w,d2
 addi.w #$10,d2
 swap d2
 cmp.l 8(a0),d2
 bhi.s @clamp
 moveq #0,d2
 move.w (v_limitright2).w,d2
 addi.w #$128,d2
 tst.b (f_lockscreen).w
 bne.s @right
 addi.w #$40,d2
@right:
 swap d2
 cmp.l 8(a0),d2
 bhs.s @done
@clamp:
 move.l d2,8(a0)
@done:
 move.l (sp)+,d2
@restore:
 move.w (sp)+,ccr
 rts
CB_AddPlayerVelocity:
 ; Preserve the original no-sign-change impulse rule and 16px velocity cap.
 move.l d2,-(sp)
 move.l $18(a0),d2
 add.l d2,d0
 eor.l d0,d2
 bpl.s @capX
 eor.l d0,d2
 sub.l d2,d0
@capX:
 tst.l d0
 bpl.s @right
 cmpi.l #-$100000,d0
 bge.s @x
 move.l #-$100000,d0
 bra.s @x
@right:
 cmpi.l #$100000,d0
 bcs.s @x
 move.l #$100000,d0
@x:
 move.l d0,$18(a0)
 move.l $1C(a0),d2
 add.l d2,d1
 eor.l d1,d2
 bpl.s @capY
 eor.l d1,d2
 sub.l d2,d1
@capY:
 tst.l d1
 bpl.s @down
 cmpi.l #-$100000,d1
 bge.s @y
 move.l #-$100000,d1
 bra.s @y
@down:
 cmpi.l #$100000,d1
 bcs.s @y
 move.l #$100000,d1
@y:
 move.l d1,$1C(a0)
 move.b #8,7(a0)
 bclr #0,$25(a0)
 move.l (sp)+,d2
 rts
CB_BBZ_EmptyGrab:
 ; Retail's capture gate requires a second player. Solo play follows the
 ; same visible descent/open/retreat cycle, with an empty claw and no player lock.
 movea.w (CB_Work).w,a0
 tst.b $13(a0)
 beq.s @descend
 subq.b #1,$13(a0)
 rts
@descend:
 move.w (CB_PlayerProxy+8).w,8(a6)
 move.w (CB_PlayerProxy+$C).w,d0
 subi.w #$24,d0
 sub.w $1C(a6),d0
 addi.w #$10,$C(a6)
 cmp.w $C(a6),d0
 bgt.s @animate
 move.w d0,$C(a6)
 move.b #8,$25(a6) ; original open-claw/retreat state
 bset #4,(CB_SceneFlags).w
 bne.s @animate
 tst.b $29(a0)
 bne.s @animate
 move.b #$80,$29(a0) ; original root's timed attack-cycle handshake
@animate:
 jmp (CB_sub_8B3968).l

CB_HoldPlayer:
 move.w d0,8(a0)
 move.w d1,$C(a0)
 clr.l $18(a0)
 clr.l $1C(a0)
 move.b #$E,7(a0)
 rts
CB_PlacePlayer:
 move.w d0,8(a0)
 move.w d1,$C(a0)
 clr.l $18(a0)
 clr.l $1C(a0)
 move.b #2,7(a0)
 bset #0,$25(a0)
 rts
CB_PlacePlayerFeet:
 moveq #0,d2
 move.b $23(a0),d2
 sub.w d2,d1
 bra.s CB_PlacePlayer
CB_SolidPlayer:
 ; Original sub88F980: mode0 detects without response; mode1 is a vertical
 ; landing surface; modes2/3 resolve the selected penetration axis.
 move.w d0,-(sp)
 movem.l d2-d7/a1,-(sp)
 jsr (CB_ResolveOverlap).l
 bcc.w @miss
 move.w 28(sp),d2
 andi.w #3,d2
 beq.w @miss
 cmpi.w #1,d2
 bne.s @full
 btst #0,$25(a0)
 bne.w @miss
 tst.l $1C(a0)
 bmi.w @miss
 moveq #0,d2
 moveq #0,d3
 move.b $23(a0),d2
 move.b $23(a6),d3
 add.w d3,d2
 move.w $C(a6),d1
 cmp.w $C(a0),d1
 bpl.s @above
 neg.w d2
@above:
 sub.w d2,d1
 addq.w #1,d1
 move.w 8(a0),d0
 bra.s @vertical
@full:
 cmp.w 8(a0),d0
 beq.s @fullVertical
 move.w d0,8(a0)
 clr.l $18(a0)
 bra.s @hit
@fullVertical:
 move.b 7(a0),d2
 cmpi.b #4,d2
 beq.s @checkRising
 cmpi.b #8,d2
 beq.s @checkRising
 cmpi.b #$C,d2
 beq.s @checkRising
 cmpi.b #$2A,d2
 bne.s @vertical
@checkRising:
 tst.l $1C(a0)
 bmi.s @miss
@vertical:
 cmp.w $C(a0),d1
 beq.s @hit
 move.w d1,$C(a0)
 clr.l $1C(a0)
 cmp.w $C(a6),d1
 bge.s @hit
 bset #0,$25(a0)
 move.b #2,7(a0)
@hit:
 movem.l (sp)+,d2-d7/a1
 addq.w #2,sp
 moveq #-1,d0
 rts
@miss:
 movem.l (sp)+,d2-d7/a1
 addq.w #2,sp
 moveq #0,d0
 rts

CB_ContactDirection:
 ; Rebound attacking actors vertically, matching the source hit response.
 moveq #0,d0
 move.l $1C(a0),d1
 neg.l d1
 subi.l #$4000,d1
 bra.w CB_AddPlayerVelocity

CB_OnScreen:
 move.w 8(a6),d0
 move.w $C(a6),d1
CB_PointOnScreen:
 sub.w (v_screenposx).w,d0
 addi.w #128,d0
 cmpi.w #576,d0
 bhi.s @outside
 sub.w (v_screenposy).w,d1
 addi.w #128,d1
 cmpi.w #480,d1
 bhi.s @outside
 andi #$FE,ccr
 rts
@outside: ori #1,ccr
 rts
CB_Despawn:
 bsr.s CB_OnScreen
 bcc.s @keep
 bra.w CB_Delete
@keep:rts
CB_ClearEntranceObjects:
 ; Arenas have an exclusive boss object layout; pending level-art loads must
 ; not overwrite boss sprites after transition-resident bank installation.
 jmp (ClearPLC).l
CB_Sound:
 cmpi.b #$2A,d0
 bhs.s @effect
 jmp (CB_PlayMusic).l
@effect:
 cmpi.b #$F0,d0
 beq.s @fade
 cmpi.b #$F1,d0
 beq.s @stop
 cmpi.b #$31,d0
 beq.s @hit
 cmpi.b #$40,d0
 beq.s @hit
 cmpi.b #$32,d0
 beq.s @rumble
 cmpi.b #$3A,d0
 beq.s @bumper
 cmpi.b #$2E,d0
 beq.s @break
 cmpi.b #$3F,d0
 beq.s @break
 cmpi.b #$41,d0
 beq.s @wall
 move.w #sfx_Bomb,d0
 bra.s @play
@hit: move.w #sfx_HitBoss,d0
 bra.s @play
@rumble: move.w #sfx_Rumbling,d0
 bra.s @play
@bumper: move.w #sfx_Bumper,d0
 bra.s @play
@break: move.w #sfx_BreakItem,d0
 bra.s @play
@wall: move.w #sfx_WallSmash,d0
@play: jmp (PlaySound_Special).l
@fade: move.w #bgm_Fade,d0
 jmp (PlaySound).l
@stop: move.w #bgm_Stop,d0
 jmp (PlaySound).l
CB_ControllerFault:
 ; Fail visibly through the existing CPU exception handler, never return as
 ; if an unsupported controller operation completed successfully.
 jmp (ErrorTrap).l

; Native floor query using the original source point D0/D1. Return corrected
; D1 and Z clear on contact; Z set while above the floor.
CB_TerrainProbe:
 movem.l d2-d7/a0-a5,-(sp)
 move.w d0,-(sp)
 move.w d1,-(sp)
 move.w d0,d3
 move.w d1,d2
 lea (v_anglebuffer).w,a4
 clr.b (a4)
 movea.w #16,a3
 moveq #0,d6
 moveq #$D,d5
 jsr (FindFloor).l
 cmpi.w #-16,d1
 blt.s @miss
 tst.w d1
 bgt.s @miss
 add.w (sp)+,d1
 move.w (sp)+,d0
 movem.l (sp)+,d2-d7/a0-a5
 andi #$FB,ccr
 rts
@miss:
 move.w (sp)+,d1
 move.w (sp)+,d0
 movem.l (sp)+,d2-d7/a0-a5
 ori #4,ccr
 rts

CB_RestoreArenaArt:
 ; Source PLC layout is identical to Sonic 1: count-minus-one then six-byte
 ; art pointer/VRAM destination records. The arena config owns tile placement.
 movem.l d0/a0-a2,-(sp)
 movea.l a0,a1
 jsr (ClearPLC).l
 lea (v_plc_buffer).w,a2
 move.w (a1)+,d0
 bmi.s @done
@copy:
 move.l (a1)+,(a2)+
 move.w (a1)+,(a2)+
 dbf d0,@copy
@done:
 movem.l (sp)+,d0/a0-a2
 rts

CB_SpawnArenaProjectile:
 ; Source $2D0 is the released small animal on enemy destruction, not a
 ; hostile projectile. Reuse Sonic 1 animal behavior as requested for equivalents.
 movem.l d0-d2/a0-a1,-(sp)
 jsr (FindFreeObj).l
 bne.s @done
 move.l #Animals,(a1)
 move.w 8(a6),obX(a1)
 move.w $C(a6),obY(a1)
@done:
 movem.l (sp)+,d0-d2/a0-a1
 rts

 include "_inc/Chaotix Boss Source.asm"
