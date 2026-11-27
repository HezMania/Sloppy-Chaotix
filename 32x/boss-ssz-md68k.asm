; SSZ's fixed machinery was rendered by the Mega Drive in Chaotix.
; Its original 176-tile atlas is already resident at CB_SSZ_BossArtTile.
; Append the original six-byte mappings to the frame-owned native SAT.
; A2/D5 are BuildSprites' output cursor/count. No persistent RAM is added.
CB_AppendSSZMD:
 cmpi.b #3,(v_egg_encounter).w
 bne.w @done
 movem.l d0-d4/d6-d7/a0-a1,-(sp)
 moveq #0,d6
@pass:
 ; Retail wire prepends the later-created shutter before fixed machinery.
 ; Lower SAT indices win native sprite overlap: preserve that exact order.
 lea (v_lvlobjspace).w,a0
 moveq #95,d7
@actor:
 cmpi.l #CB_Actor,(a0)
 bne.w @next
 cmpi.w #$404,8+$24(a0)
 bne.s @animated
 tst.w d6
 beq.w @next
 cmpi.l #CB_unk_9D22DA,8+$10(a0)
 beq.s @mappingReady
 bra.w @next
@animated:
 tst.w d6
 bne.w @next
 ; Retail class $0E is the animated central machinery shutter. Its two
 ; animation sequences select exactly these six original MD mappings.
 cmpi.b #$0E,8+$24(a0)
 bne.w @next
 move.l 8+$10(a0),d0
 cmpi.l #CB_unk_9D2294,d0
 beq.s @mappingReady
 cmpi.l #CB_unk_9D229A,d0
 beq.s @mappingReady
 cmpi.l #CB_unk_9D22A0,d0
 beq.s @mappingReady
 cmpi.l #CB_unk_9D22B6,d0
 beq.s @mappingReady
 cmpi.l #CB_unk_9D22C2,d0
 beq.s @mappingReady
 cmpi.l #CB_unk_9D22CE,d0
 bne.w @next
@mappingReady:
 movea.l 8+$10(a0),a1
 move.w 8+8(a0),d3
 sub.w (v_screenposx).w,d3
 addi.w #128,d3
 move.w 8+$C(a0),d2
 sub.w (v_screenposy).w,d2
 addi.w #128,d2
 move.w 8+$20(a0),d4
 ; Standalone entry skips the retail PLC setup that writes the tile base.
 ; The arena importer already placed this exact atlas at its owned tile.
 andi.w #$F800,d4
 addi.w #CB_SSZ_BossArtTile,d4
@piece:
 cmpi.b #79,d5
 bhs.s @finished
 move.w (a1)+,d0
 move.w d0,d1
 add.w d2,d0
 andi.w #$3FF,d0
 move.w d0,(a2)+
 rol.w #4,d1
 andi.w #15,d1
 move.b d1,(a2)+
 addq.b #1,d5
 move.b d5,(a2)+
 move.w (a1)+,d0
 add.w d4,d0
 ori.w #$8000,d0 ; Machinery is above the native foreground plane.
 move.w d0,(a2)+
 move.w (a1),d0
 add.w d3,d0
 andi.w #$1FF,d0
 bne.s @xReady
 moveq #1,d0
@xReady:
 move.w d0,(a2)+
 tst.w (a1)+
 bpl.s @piece
@next:
 lea object_size(a0),a0
 dbf d7,@actor
 tst.w d6
 bne.s @finished
 moveq #1,d6
 bra.w @pass
@finished:
 movem.l (sp)+,d0-d4/d6-d7/a0-a1
@done:
 rts
