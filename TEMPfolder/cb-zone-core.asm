; Chaotix zone bosses: source records at +8 in ordinary native 74-byte slots.
; Shared work is encounter-exclusive with Egg Barrier. Original globals retain
; all128bytes; adapterfieldsA240..A27F. Proxies A280..A2FF are initialized after
; transition tilemap work and never used as rendering/terrain scratch in play.
CB_Work: equ EB_Work
CB_CameraProxy: equ $FFFFA340
CB_PlayerProxy: equ $FFFFA280
CB_PartnerProxy: equ $FFFFA2C0
CB_NativePlayer: equ $FFFFA240
CB_NativePartner: equ $FFFFA242
CB_SceneFlags: equ $FFFFA244
CB_LinkFlags: equ $FFFFA245
CB_SourceBGArt: equ $FFFFA246
CB_PoolHead: equ $FFFFA248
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
 bne.s @next
 tst.b 8+$24(a1)
 beq.s @duplicate
@next:
 lea object_size(a1),a1
 dbf d2,@existing
 lea (CB_Work).w,a1
 moveq #31,d0
@clear: clr.l (a1)+
 dbf d0,@clear
 lea (CB_CameraProxy).w,a1
 moveq #15,d0
@clearCamera: clr.l (a1)+
 dbf d0,@clearCamera
 lea (CB_NativePlayer).w,a1
 moveq #47,d0
@clearProxies: clr.l (a1)+
 dbf d0,@clearProxies
 move.w #612,(CB_SourceBGArt).w
 jsr (CB_ResetPalette).l
 move.w #CB_PlayerProxy,(CB_PlayerPointer).w
 move.w #CB_PartnerProxy,(CB_PartnerPointer).w
 move.w #v_player,(CB_NativePlayer).w
 move.w #v_tails,(CB_NativePartner).w
 move.b #1,(f_lockscreen).w
 jsr (ClearPLC).l
 move.l #CB_Actor,(a0)
 lea 8(a0),a1
 move.w a1,(CB_Tail).w
 move.w a1,(CB_PoolHead).w
 move.w #$110,6(a1)
 movem.l (sp)+,d0-d2/a1
 bra.s CB_Actor
@duplicate:
 movem.l (sp)+,d0-d2/a1
 jmp (DeleteObject).l

CB_Actor:
 movem.l d7/a0/a6,-(sp)
 lea 8(a0),a6
 bsr.w CB_SyncCamera
 bsr.w CB_SyncPlayers
 cmpi.w #$110,6(a6)
 bne.s @effect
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
 bsr.w CB_CommitCamera
 bsr.w CB_CommitPlayers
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
 jsr (DeleteObject).l
 move.w d2,obX(a0)
 move.w d3,obY(a0)
 move.l #ExplosionItem,(a0)
 move.b #2,obRoutine(a0)
 bra.s @done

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
CB_SyncCamera:
 move.w (v_screenposx).w,(CB_CameraProxy).w
 move.w (v_screenposy).w,(CB_CameraProxy+$10).w
 move.w (v_limitright2).w,(CB_CameraProxy+8).w
 move.w (v_limitleft2).w,(CB_CameraProxy+$A).w
 move.w (v_limitbtm2).w,(CB_CameraProxy+$C).w
 move.w (v_limittop2).w,(CB_CameraProxy+$E).w
 rts
CB_CommitCamera:
 move.w (CB_CameraProxy).w,(v_screenposx).w
 move.w (CB_CameraProxy+$10).w,(v_screenposy).w
 move.w (CB_CameraProxy+8).w,(v_limitright2).w
 move.w (CB_CameraProxy+$A).w,(v_limitleft2).w
 move.w (CB_CameraProxy+$C).w,(v_limitbtm2).w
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
 clr.b 5(a0)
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
 tst.b $33(a1)
 beq.s @routine
 move.b #$E,7(a0)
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
 movem.l d0-d7/a0-a6,-(sp)
 bsr.s CB_ProxyToNative
 movea.l a0,a3
 movea.l a1,a0
 tst.l (a0)
 beq.s @done
 cmpi.b #4,obRoutine(a0)
 bhs.s @done
 tst.w flashtime(a0)
 bne.s @done
 tst.b (v_invinc).w
 bne.s @done
 lea -8(a6),a2
 jsr (HurtSonic).l
 movea.l a0,a1
 movea.l a3,a0
 bsr.w CB_SyncOne
@done:
 movem.l (sp)+,d0-d7/a0-a6
 rts
CB_ShiftPlayer:
 add.l d0,8(a0)
 add.l d1,$C(a0)
 rts
CB_AddPlayerVelocity:
 ; Source impulses are additive, capped at 16 px/update on each axis.
 add.l $18(a0),d0
 cmpi.l #$100000,d0
 ble.s @left
 move.l #$100000,d0
@left:
 cmpi.l #-$100000,d0
 bge.s @x
 move.l #-$100000,d0
@x:
 move.l d0,$18(a0)
 add.l $1C(a0),d1
 cmpi.l #$100000,d1
 ble.s @up
 move.l #$100000,d1
@up:
 cmpi.l #-$100000,d1
 bge.s @y
 move.l #-$100000,d1
@y:
 move.l d1,$1C(a0)
 move.b #8,7(a0)
 bclr #0,$25(a0)
 rts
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
 ; Reuse the source penetration solver, resolving only the single native
 ; actor's proxy instead of following Chaotix's three linked physics records.
 movem.l d2-d7/a1,-(sp)
 jsr (CB_ResolveOverlap).l
 bcc.s @miss
 cmp.w 8(a0),d0
 beq.s @vertical
 move.w d0,8(a0)
 clr.l $18(a0)
 bra.s @hit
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
 moveq #-1,d0
 rts
@miss:
 movem.l (sp)+,d2-d7/a1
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
 ; Source SFX IDs share no music-command namespace with this engine.
 cmpi.b #$31,d0
 beq.s @hit
 cmpi.b #$32,d0
 beq.s @hit
 move.w #sfx_Bomb,d0
 jmp (PlaySound_Special).l
@hit:
 move.w #sfx_HitBoss,d0
 jmp (PlaySound_Special).l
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

 include "TEMPfolder/cb-zone-source.asm"
