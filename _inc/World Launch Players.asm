; Native extension in the unused tail of the palette-profile ROM gap.
; Individual capture leaves the distant follower free to approach the pad.
World_LaunchWaitImpl:
 move.w $3A(a0),d0
 beq.w @done
 movea.w d0,a2
 cmpi.w #1,$30(a2)
 bne.w @done
 lea (v_player).w,a1
 moveq #0,d5
 btst #0,$3F(a0)
 bne.s @leaderHeld
 moveq #24,d3
 moveq #6,d4
 jsr (World_LaunchNear).l
 bne.w @done
 btst #1,obStatus(a1)
 bne.w @done
 bsr.w World_LaunchLatch
 btst #0,$3F(a0)
 beq.w @done
@leaderHeld:
 bsr.w World_LaunchHoldImpl
 btst #0,(v_playermode+1).w
 beq.s @ready
 lea (v_tails).w,a1
 tst.l (a1)
 beq.s @ready
 cmpi.b #4,obRoutine(a1)
 bhs.s @ready
 moveq #1,d5
 btst #1,$3F(a0)
 bne.s @partnerHeld
 moveq #64,d3
 moveq #32,d4
 jsr (World_LaunchNear).l
 bne.s @waitPartner
 bsr.w World_LaunchLatch
 btst #1,$3F(a0)
 beq.s @waitPartner
@partnerHeld:bsr.w World_LaunchHoldImpl
@ready:
 tst.w $32(a0)
 bne.s @charge
 move.w #60,$32(a0)
 move.w #sfx_SpinRev,d0
 jsr (PlaySound_Special).l
@charge:
 subq.w #1,$32(a0)
 bne.s @done
 clr.w $34(a0)
 move.w #7872,(v_limitright2).w
 move.w #2,$30(a2)
 addq.w #1,$30(a0)
 rts
@waitPartner:clr.w $32(a0)
@done:rts
World_LaunchLatch:
 lea (v_bbz_effects+8).w,a3
 tst.w d5
 beq.s @owner
 addq.w #2,a3
@owner:
 move.w (a3),d0
 beq.s @take
 cmp.w a0,d0
 bne.s @done
@take:move.w a0,(a3)
 bset d5,$3F(a0)
 ; The owner word locks primary physics/A-swapping. Keep primary33 clear
 ; so TailsCPU_Spawning can still recover an offscreen follower nearby.
 clr.b $33(a1)
 tst.w d5
 beq.s @pose
 move.b #1,$33(a1)
 move.w #6,(v_tailscpu).w
@pose:
 cmpi.w #4,(v_playermode).w
 blo.s @roll
 tst.b obSubtype(a1)
 bne.s @roll
 clr.b (knuxState).w ; captured Knuckles must leave glide/slide/climb animation
@roll:
 move.b #14,obHeight(a1)
 move.b #7,obWidth(a1)
 clr.b obSpinDash(a1)
 bclr #1,obStatus(a1)
 bclr #3,obStatus(a1)
 bclr #5,obStatus(a1)
 bset #2,obStatus(a1)
 clr.b obAngle(a1)
 move.b #id_Roll,obAnim(a1)
@done:rts
World_LaunchHoldImpl:
 move.w obX(a2),d0
 addq.w #8,d0
 move.w obY(a2),d1
 moveq #0,d2
 move.b obHeight(a1),d2
 sub.w d2,d1
 jsr (CTTZ_SnapActor).l
 move.w #$1000,obInertia(a1) ; animate fast without physical movement
 move.b #id_Roll,obAnim(a1)
 rts

; Rebase the configured party to the actual physical leader before banks and
; player records are rebuilt. Palette profiles and species then match the
; character the user was controlling, including a previous A-button swap.
Combi_CommitPartyRoles:
 movem.l d0-d3/a0-a1,-(sp)
 btst #0,(v_playermode+1).w
 beq.w @done
 cmpi.l #SonicPlayer,(v_player).w
 bne.w @done
 jsr (Combi_LeaderTag).l
 cmp.b (v_player+obSubtype).w,d0
 beq.w @done
 moveq #0,d1
 move.b (v_combi_leader).w,d1
 bne.s @configured
 cmpi.w #4,(v_playermode).w
 blo.s @legacy
 moveq #3,d1
 bra.s @configured
@legacy:
 moveq #1,d1
 btst #1,(v_playermode+1).w
 beq.s @configured
 moveq #2,d1
@configured:subq.w #1,d1 ; previous leader becomes the new follower
 jsr (Combi_ResolveLeader).l
 move.w d0,d2
 addq.b #1,d0
 move.b d0,(v_combi_leader).w
 tst.b d1
 bne.s @choice
 moveq #7,d1
@choice:move.b d1,(v_combi_choice).w
 clr.b (v_placeholdercharacter).w
 moveq #1,d0
 cmpi.b #1,d2
 bne.s @knuckles
 moveq #3,d0
@knuckles:
 cmpi.b #2,d2
 beq.s @knuxMode
 cmpi.b #2,d1
 bne.s @mode
@knuxMode:moveq #5,d0
@mode:move.w d0,(v_playermode).w
@done:movem.l (sp)+,d0-d3/a0-a1
 rts
