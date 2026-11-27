        include "32x/generated/object-ids.asm"
        include "32x/boss-pipeline-native-abi.asm"
; 32X header/startup. The Sega initial program must stay unmodified at $3F0.
        include "32x/vectors.asm"
        dc.b 'SONIC ENGINE 32X'
        dc.l 0
        dc.l $A0000,0,Mars_SH2End-Mars_SH2Program
        dc.l $06000400,$06000500,$06000000,$06000200
Mars_ColdStart:
        incbin "32x/mars_init.bin"
        ; Physical header/IP end here. Native labels now use the fixed ROM
        ; mirror while the output file retains its physical cartridge offsets.
        obj $880000+*
Mars_HotStart:
        move.w #$2700,sr
        ; The official initial program enters at $880800 with RV=0. Keep
        ; both execution and BIOS interrupt jump stubs in that same mapping.
        clr.w ($A1512C).l
        move.w #$FFFF,($A15122).l
        move.l #v_systemstack&$FFFFFF,sp
        jmp (GameProgram).l

 ; Transfer only submitted native sprites and their terminating empty entry.
; Most gameplay objects now render on the 32X; copying all 80 wastes blanking.
Mars_UploadSprites:
        cmpi.b #id_MM,(v_zone).w
        bne.s @count
        cmpi.b #id_Level,(v_gamemode).w
        bne.s @invalidateEmpty
        tst.b (v_spritecount).w
        bne.s @invalidateEmpty
        ; BuildSprites keeps the empty first SAT entry unchanged until a
        ; native sprite is submitted. Keep the first clearing upload, then
        ; avoid repeating its eight-byte DMA during MM's 32X-only frames.
        tst.b (v_mm_scenery+$1D).w
        bne.s @emptyDone
        move.b #1,(v_mm_scenery+$1D).w
        bra.s @count
@invalidateEmpty:
        clr.b (v_mm_scenery+$1D).w
@count:
        moveq #0,d1
        move.b (v_spritecount).w,d1
        addq.w #1,d1
        cmpi.w #80,d1
        bls.s @countReady
        moveq #80,d1
@countReady:
        lsl.w #3,d1
        lea (v_spritetablebuffer).w,a0
        move.w #vram_sprites,d2
        jmp (BBZ_UploadArt).l
@emptyDone:
        rts

Mars_WaitQueued:
        cmpi.b #1,(v_egg_encounter).w
        blo.s @legacy
        cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
        bne.s @legacy
        cmpi.w #2,(BPN_Mode).l
        bne.s @legacy
        jmp (BPN_LatePump).l
@legacy:
        cmpi.w #$3210,(v_mars_master).w
        bne.s @done
        move.w (v_mars_seq).w,d1
        ; Bound the wait so an unresponsive renderer cannot stall the game.
        move.w #$500,d0
@wait:
        cmp.w ($A1512A).l,d1
        beq.s @done
        ; Leave time to arm the native upload even if the 32X is still busy.
        cmpi.b #$DC,($C00008).l
        bhs.s @done
        dbf d0,@wait
@done:
        rts

Mars_ConsumeFrame:
        cmpi.b #1,(v_egg_encounter).w
        blo.s @legacy
        cmpi.b #7,(v_egg_encounter).w
        bhi.s @legacy
        cmpi.b #id_Level,(v_gamemode).w
        bne.s @legacy
        tst.w (v_debuguse).w
        bne.s @checkOwner
        ; Cold intent owns the final legacy descriptor before ColdPhase1 is
        ; published. An IRQ must not add4000 between that publication and the
        ; Master's exact capture validation, or its required ACK can be lost.
        cmpi.w #2,(BPN_ModeRequest).l
        beq.s @done
@checkOwner:
        cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
        bne.s @legacy
        cmpi.w #2,(BPN_Mode).l
        beq.s @done
@legacy:
        cmpi.b #id_Level,(v_gamemode).w
        bne.s @done
        move.w ($A15128).l,d0
        btst #0,d0
        bne.s @done
        ori.w #$4000,d0
        move.w d0,($A15128).l
@done:
        rts

Mars_VBlank:
        move.w ($A1512A).l,d0
        btst #0,d0
        bne.s @hudTransfer
        move.w d0,(v_mars_ack).w
@hudTransfer:
        cmpi.b #id_Level,(v_gamemode).w
        bne.s Mars_Publish ; keep startup and non-gameplay layer state current
        rts

; Frame packet. Coordinates are biased by 64 and use nine bits.
; COMM0: Sonic angle, flip and frame. COMM2: layout and body pose.
; COMM4: tail pose and Sonic X. COMM6: low Tails X bits and Sonic Y.
; COMM8: remaining Tails coordinates, HUD flags, and sequence.
; COMM12/14: camera and remaining Tails Y bits.
Mars_Publish:
        movem.l d0-d7/a0-a4,-(sp)
        cmpi.b #1,(v_egg_encounter).w
        blo.s @notParking
        tst.b (BPN_ColdPhase).w
        bne.w @done
@notParking:
        cmpi.w #$3210,(v_mars_master).w
        beq.s @ready
        cmpi.w #$3210,($A1512C).l
        bne.w @waiting
        cmpi.w #$51A7,($A1512E).l
        bne.w @waiting
        move.w #$3210,(v_mars_master).w
        move.w #$51A7,(v_mars_slave).w
@ready:
        cmpi.b #1,(v_egg_encounter).w
        blo.s @legacyTransfers
        cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
        bne.s @legacyTransfers
        cmpi.w #2,(BPN_Mode).l
        bne.s @legacyTransfers
        move.w #1,(BPN_PreparingSnapshot).l
        bsr.w Mars_SendStage
        bsr.w Mars_SendHud
        clr.w (BPN_PreparingSnapshot).l
        bra.s @descriptorStart
@legacyTransfers:
        bsr.w Mars_SendStage
        tst.w d0
        bmi.w @done
        bsr.w Mars_SendHud
        tst.w d0
        bmi.w @done
        bsr.w Mars_SendObjects
        tst.w d0
        bmi.w @done
@descriptorStart:
        moveq #0,d4
        move.w #$A000,d5 ; layout 5 disables the bitmap
        moveq #64,d6
        moveq #64,d7
        movea.w #64,a2
        movea.w #64,a3
        suba.l a4,a4 ; body priority and the top pose bit
        clr.w (v_mars_mode).w
        cmpi.b #id_Level,(v_gamemode).w
        bne.w @send
        moveq #0,d5
        tst.b (v_zone).w
        bne.s @ghz
        move.w #1,(v_mars_mode).w
        bra.s @actors
@ghz:
        cmpi.b #id_BBZ,(v_zone).w
        blo.s @greenHill
        move.w #$8000,d5
        cmpi.b #id_AA,(v_zone).w
        blo.s @checkGrow
        tst.b (v_aa_effects+16).w
        beq.s @checkGrow
        move.w #$E000,d5 ; layout7 = primary character at half size
        bra.s @bbzSizeReady
@checkGrow:
        tst.b (v_bbz_effects+2).w
        beq.s @bbzSizeReady
        move.w #$C000,d5 ; layout 6 = BBZ with the primary player grown
@bbzSizeReady:
        bra.s @actors
@greenHill:
        move.b (v_act).w,d5
        addq.w #1,d5
        ror.w #3,d5
@actors:
        tst.w (v_debuguse).w
        bne.w @send
        lea (v_player).w,a0
        tst.b obSubtype(a0)
        beq.s @sonicPose
        btst #0,(v_playermode+1).w
        beq.w @body
        lea (v_tails).w,a0 ; Sonic follows Tails in mode 3
@sonicPose:
        bsr.w Mars_ReadPose
        tst.w d3
        bmi.s @partner
        move.w d0,d6
        move.w d1,d7
        addi.w #64,d0
        addi.w #64,d1
        move.w d0,(v_mars_x).w
        move.w d1,(v_mars_y).w
        ori.w #2,(v_mars_mode).w
        tst.b obSpinDash(a0)
        beq.s @base
        jsr (Super_IsActor).l
        tst.b d0
        bne.s @base
        cmpi.w #4,(v_playermode).w
        bhs.s @base
        addi.w #88,d2
@base:
        move.w d2,d4
        btst #0,obStatus(a0)
        beq.s @priority
        ori.w #$80,d4
@priority:
        btst #2,d3
        beq.s @angle
        ori.w #$800,d5
@angle:
        btst #1,obStatus(a0)
        bne.s @partner
        cmpi.b #id_Walk,obAnim(a0)
        beq.s @rotate
        cmpi.b #id_Run,obAnim(a0)
        beq.s @rotate
        cmpi.b #id_Push,obAnim(a0)
        bne.s @partner
@rotate:
        moveq #0,d0
        move.b obAngle(a0),d0
        lsl.w #8,d0
        or.w d0,d4
@partner:
        lea (v_player).w,a0
        tst.b obSubtype(a0)
        bne.s @body
        btst #0,(v_playermode+1).w
        beq.w @send
        lea (v_tails).w,a0
@body:
        bsr.w Mars_ReadPose
        tst.w d2
        bne.s @bodyVisible
        ; Secondary Sonic clones use native frame0 for the first spindash
        ; pose, which the clone packer maps to source frame88. Keep hidden
        ; submissions and the real Tails bank's empty frame0 hidden.
        tst.w d3
        bmi.s @tail
        tst.b obSpinDash(a0)
        beq.s @tail
        jsr (Combi_TestTails).l
        bne.s @tail
@bodyVisible:
        movea.w d0,a2
        movea.w d1,a3
        ori.w #4,(v_mars_mode).w
        bsr.w Mars_PackTailsPose
        ; Pose bits 0-10 go directly into COMM2. Bit 11 skips Sonic priority.
        move.w d2,d0
        andi.w #$800,d0
        add.w d0,d0
        andi.w #$7FF,d2
        or.w d0,d2
        or.w d2,d5
@tail:
        lea (v_tails_tail).w,a0
        bsr.w Mars_ReadPose
        tst.w d2
        beq.s @send
        btst #2,(v_mars_mode+1).w
        bne.s @tailPriorityReady
        btst #2,d3
        beq.s @tailPriorityReady
        move.w a4,-(sp)
        ori.w #$4000,(sp)
        movea.w (sp)+,a4 ; standalone tails retain their submitted priority
@tailPriorityReady:
        lea (Mars_TailFrameIDs).l,a1
        move.b (a1,d2.w),d2
        andi.w #3,d3
        lsl.w #5,d3
        or.w d3,d2
        lsl.w #8,d2
        add.w d2,d2
        or.w d2,d6
        ; Use the final body position after any platform moved the player.
        btst #2,(v_mars_mode+1).w
        bne.s @send
        ; When the body flashes, use the origin copied by the tail object.
        ori.w #4,(v_mars_mode).w
        movea.w d0,a2
        movea.w d1,a3
@send:
        move.w a2,d0
        andi.w #$7F,d0
        ror.w #7,d0
        or.w d0,d7
        move.w a2,d0
        andi.w #$180,d0
        add.w d0,d0
        move.w a3,d1
        andi.w #$F0,d1
        lsl.w #6,d1
        or.w d1,d0
        move.w a4,d2
        andi.w #$8000,d2
        or.w d2,d0
        moveq #0,d1
        move.b (v_mars_seq+1).w,d1
        addq.b #2,d1
        andi.w #$E,d1
        move.w d5,d2
        andi.w #$E000,d2
        cmpi.w #$A000,d2
        beq.s @packet
        lea (v_objspace+object_size).w,a0
        cmpi.l #HUD,(a0)
        bne.s @packet
        move.l #Map_HUD32X,obMap(a0)
@hudFlags:
        moveq #0,d2
        move.b obFrame(a0),d2
        lsl.w #5,d2
        ori.w #$10,d2
        tst.b (v_player+obSubtype).w
        beq.s @hudReady
        ori.w #$80,d2
@hudReady:
        or.w d2,d1
@packet:
        or.w d0,d1
        cmpi.b #1,(v_egg_encounter).w
        blo.s @legacyPacket
        cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
        bne.s @legacyPacket
        cmpi.w #2,(BPN_Mode).l
        bne.s @legacyPacket
        jsr (BPN_CapturePacket).l
        bra.w @done
@legacyPacket:
        move.w d1,(v_mars_seq).w
        move.w d1,d0
        ori.w #1,d0
        move.w d0,($A15128).l
        move.w d4,($A15120).l
        move.w d5,($A15122).l
        move.w d6,($A15124).l
        move.w d7,($A15126).l
        move.w a3,d0
        andi.w #$100,d0
        lsl.w #7,d0
        move.w (v_screenposx).w,d2
        andi.w #$3FFF,d2
        or.w d2,d0
        move.w a4,d2
        andi.w #$4000,d2
        or.w d2,d0
        move.w d0,($A1512C).l
        move.w a3,d0
        andi.w #$F,d0
        ror.w #4,d0
        move.w (v_screenposy).w,d2
        andi.w #$FFF,d2
        or.w d2,d0
        move.w d0,($A1512E).l
        move.w d1,($A15128).l
        addq.w #1,(v_mars_publishcount).w
        bra.s @done
@waiting:
        move.w #$FFFF,($A15122).l
        cmpi.w #8,(v_vbla_word).w
        blo.s @done
        move.w #$FFFF,($A15128).l ; wake the SH-2's sequence poll on reset
@done:
        movem.l (sp)+,d0-d7/a0-a4
        rts

 ; Stage identity is transferred only on entry, before any frame is published.
Mars_SendStage:
        cmpi.b #id_Level,(v_gamemode).w
        bne.w @unchanged
        moveq #0,d2
        move.w (v_zone).w,d2
        addq.w #1,d2
        swap d2
        tst.b (v_egg_encounter).w
        beq.s @ordinaryStage
        move.l #$09010000,d2
        cmpi.b #1,(v_egg_encounter).w
        beq.s @eggProfile
        moveq #0,d0
        move.b (v_egg_encounter).w,d0
        cmpi.w #6,d0
        blo.s @zoneBossBank
        moveq #14,d0
        cmpi.b #7,(v_egg_encounter).w
        bne.s @bossBank
        moveq #15,d0
        bra.s @bossBank
@zoneBossBank:
        addq.w #8,d0
@bossBank:
        lsl.l #8,d0
        lsl.l #8,d0
        lsl.l #8,d0
        ori.l #$00010000,d0
        cmpi.b #7,(v_egg_encounter).w
        bne.s @bossIdentity
        eori.l #$00030000,d0
@bossIdentity:
        move.l d0,d2
        bra.w @stageReady
@eggProfile:
        move.w (EB_word_FFFC2E).w,d0
        andi.w #15,d0
        add.w d0,d0
        or.w d0,d2
        move.w (EB_word_FFFC2A).w,d0
        beq.s @eggStageReady
        movea.w d0,a0
        tst.b $34(a0)
        bmi.s @eggStageReady
        btst #1,$34(a0)
        beq.s @eggStageReady
        ori.w #1,d2
@eggStageReady:
        bra.w @stageReady
@ordinaryStage:
        cmpi.b #id_ISL,(v_zone).w
        bne.s @checkCTTZTime
        swap d2
        move.w (v_island_time).w,d0
        andi.w #6,d0
        lsl.w #8,d0
        lsl.w #3,d0
        or.w d0,d2
        swap d2
        bra.w @stageReady
@checkCTTZTime:
        cmpi.b #id_CTZ,(v_zone).w
        bne.s @checkMMTime
        swap d2
        move.w (v_cttz_time).w,d0
        andi.w #6,d0
        lsl.w #8,d0
        lsl.w #3,d0
        or.w d0,d2
        swap d2
        bra.w @stageReady
@checkMMTime:
        cmpi.b #id_MM,(v_zone).w
        bne.s @checkAATime
        swap d2
        move.w (v_mm_time).w,d0
        lsl.w #8,d0
        lsl.w #3,d0
        or.w d0,d2
        swap d2
        bsr.w Mars_WaterFlags
        bra.w @stageReady
@checkAATime:
        cmpi.b #id_AA,(v_zone).w
        bne.s @checkSSZTime
        swap d2
        move.w (v_aa_time).w,d0
        lsl.w #8,d0
        lsl.w #3,d0
        or.w d0,d2
        swap d2
        bra.w @stageReady
@checkSSZTime:
        cmpi.b #id_SSZ,(v_zone).w
        bne.s @checkBBZTime
        swap d2
        move.w (v_ssz_time).w,d0
        lsl.w #8,d0
        lsl.w #3,d0
        or.w d0,d2
        swap d2
        bra.w @stageReady
@checkBBZTime:
        cmpi.b #id_BBZ,(v_zone).w
        bne.w @checkWorldTime
        ; Bits 28/29 identify morning/day/evening/night; low 16 bits retain
        ; cap states, lift phase and all four tile-animation poses.
        swap d2
        move.w (v_bbz_time).w,d0
        lsl.w #8,d0
        lsl.w #3,d0
        or.w d0,d2
        swap d2
        moveq #0,d0
        move.b (v_bbz_effects+15).w,d0
        lsl.w #2,d0
        move.b (v_bbz_effects+14).w,d1
        andi.w #3,d1
        or.w d1,d0
        or.w d0,d2
        bsr.w Mars_AnimationPoses
        or.w d3,d2
        moveq #0,d0
        move.b (v_bbz_effects+3).w,d0
        lsl.w #4,d0
        or.w d0,d2
@stageReady:
        cmpi.b #1,(v_egg_encounter).w
        blo.s @legacyStage
        cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
        bne.s @legacyStage
        tst.w (BPN_PreparingSnapshot).l
        beq.s @legacyStage
        jmp (BPN_CaptureStage).l
@legacyStage:
        cmp.l (v_mars_stagesent).w,d2
        beq.w @unchanged
        move.l d2,($A15120).l
        ; Replacing S_OK releases the slave; COMM4/6 cannot be overwritten by
        ; startup's COMM12/14 readiness markers before this stage is latched.
        move.l #$02000000+CTTZ_32XBank,($A15124).l
        cmpi.b #id_ISL,(v_zone).w
        bne.s @worldPointer
        move.l #$02000000+Island_32XBank,($A15124).l
@worldPointer:
        cmpi.b #id_WORLD,(v_zone).w
        bne.s @checkMMPointer
        move.l #$02000000+World_32XBank,($A15124).l
@checkMMPointer:
        cmpi.b #id_MM,(v_zone).w
        bne.s @residentPointerReady
        move.l #$02000000+MMBankROM,($A15124).l
@residentPointerReady:
        tst.b (v_egg_encounter).w
        beq.s @eggPointerReady
        cmpi.b #1,(v_egg_encounter).w
        bne.s @otherBossPointer
        move.l #$02000000+Egg_32XBank,($A15124).l
        bra.s @eggPointerReady
@otherBossPointer:
        moveq #0,d0
        move.b (v_egg_encounter).w,d0
        subq.w #2,d0
        lsl.w #2,d0
        lea (CB_BankPointers).l,a0
        move.l (a0,d0.w),($A15124).l
@eggPointerReady:
        move.w #$6009,d0
        bsr.w Mars_ObjectExchange
        tst.w d0
        bmi.s @done
        move.l d2,(v_mars_stagesent).w
@unchanged:
        moveq #0,d0
@done:
        rts

@checkWorldTime:
        cmpi.b #id_WORLD,(v_zone).w
        bne.w @stageReady
        swap d2
        move.w (v_world_time).w,d0
        andi.w #6,d0
        lsl.w #8,d0
        lsl.w #3,d0
        or.w d0,d2
        swap d2
        moveq #0,d0
        move.w (v_screenposx).w,d1
        cmpi.w #384,d1
        blo.s @worldZoneReady
        addq.w #1,d0
        cmpi.w #1216,d1
        blo.s @worldZoneReady
        addq.w #1,d0
        cmpi.w #2304,d1
        blo.s @worldZoneReady
        addq.w #1,d0
        cmpi.w #4112,d1
        blo.s @worldZoneReady
        addq.w #1,d0
@worldZoneReady:
        ; Source region3 starts dark, then the roulette's direct palette
        ; writes light one attraction at a time. Carry that active phase
        ; separately from the scenery region so later updates retain it.
        cmpi.w #3,d0
        bne.s @worldRoulettePaletteReady
        btst #6,(World_StageFlagsD).w
        beq.s @worldRoulettePaletteReady
        moveq #5,d0
@worldRoulettePaletteReady:
        moveq #0,d1
        move.b ($FFFF9FAD).w,d1
        andi.w #31,d1
        lsl.w #3,d1
        or.w d1,d0
        moveq #0,d1
        move.b ($FFFF9FAA).w,d1
        andi.w #7,d1
        lsl.w #8,d1
        or.w d1,d0
        moveq #0,d1
        move.b ($FFFF9FAB).w,d1
        andi.w #15,d1
        lsl.w #8,d1
        lsl.w #3,d1
        or.w d1,d0
        tst.b ($FFFF9FAC).w
        beq.s @worldPaletteReady
        ori.w #$8000,d0
@worldPaletteReady:
        or.w d0,d2
        bra.w @stageReady

; Pack the live HUD into one eight-byte transfer before publishing the poses.
; Debug camera coordinates already travel in the pose packet.
Mars_SendHud:
        cmpi.b #id_Level,(v_gamemode).w
        bne.w @skip
        cmpi.b #1,(v_egg_encounter).w
        blo.s @liveHud
        cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
        bne.s @liveHud
        tst.w (BPN_PreparingSnapshot).l
        bne.s @snapshot
@liveHud:
        move.w ($A1512A).l,d0
        btst #0,d0
        bne.s @busy
        move.w d0,(v_mars_ack).w
@busy:
        move.w #$4007,($A15128).l
@snapshot:
        move.l (v_score).w,d0
        moveq #0,d1
        tst.w (f_debugmode).w
        beq.s @normal
        move.w (v_player+obX).w,d0
        swap d0
        move.w (v_player+obY).w,d0
        move.b (v_spritecount).w,d1
        add.b d1,d1
        ori.b #1,d1
        bra.s @pack
@normal:
        lsl.l #8,d0
        lsl.l #2,d0
        move.b (v_timesec).w,d0
        andi.b #$3F,d0
        moveq #0,d2
        move.b (v_timemin).w,d2
        lsl.w #6,d2
        or.w d2,d0
@pack:
        move.w (v_rings).w,d2
        cmpi.w #999,d2
        bls.s @ringLimitReady
        move.w #999,d2
@ringLimitReady:
        moveq #0,d3
        move.b (v_framebyte).w,d3
        lsr.w #2,d3
        andi.w #7,d3
        lsl.w #8,d3
        add.w d3,d3
        add.w d3,d3
        or.w d3,d2
        cmpi.b #id_BBZ,(v_zone).w
        bne.s @wallFlagsReady
        moveq #0,d3
        move.b (v_bbz_effects+6).w,d3
        andi.w #7,d3
        ror.w #3,d3
        or.w d3,d2
@wallFlagsReady:
        swap d2
        move.w d1,d2
        move.b (v_lives).w,d1
        lsl.w #8,d1
        or.w d1,d2
        cmpi.b #1,(v_egg_encounter).w
        blo.s @legacyHud
        cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
        bne.s @legacyHud
        tst.w (BPN_PreparingSnapshot).l
        beq.s @legacyHud
        jmp (BPN_CaptureHud).l
@legacyHud:
        move.l d0,($A15120).l
        move.l d2,($A15124).l
        move.w #$4001,d0
        tst.b (v_blue_ring).w
        beq.s @ringHudReady
        addq.w #2,d0
@ringHudReady:
        bsr.s @exchange
        tst.w d0
        bmi.s @failed
@skip:
        moveq #0,d0
        rts
@exchange:
        move.w d0,($A15128).l
        moveq #127,d3
@wait:
        cmp.w ($A1512A).l,d0
        beq.s @skip
        dbf d3,@wait
@failed:
        addq.w #1,(v_mars_hudfail).w
        move.w #$4007,($A15128).l
        moveq #-1,d0
        rts

; Use the native display queue as the visibility authority for flashing,
; debug placement and objects that did not submit a sprite this frame.
Mars_ReadPose:
        moveq #0,d2
        moveq #-1,d3
        tst.l (a0)
        beq.s @done
        lea (v_spritequeue).w,a1
        move.w obPriority(a0),d0
        andi.w #$380,d0
        adda.w d0,a1
        move.w (a1)+,d1
        lsr.w #1,d1
        subq.w #1,d1
        bmi.s @done
        move.w a0,d0
@find:
        cmp.w (a1)+,d0
        dbeq d1,@find
        bne.s @done
        move.w obX(a0),d0
        sub.w (v_screenposx).w,d0
        addi.w #64,d0
        cmpi.w #448,d0
        bhs.s @done
        move.w obY(a0),d1
        sub.w (v_screenposy).w,d1
        addi.w #64,d1
        cmpi.w #352,d1
        bhs.s @done
        move.b obFrame(a0),d2
        moveq #3,d3
        and.b obRender(a0),d3
        btst #7,obGfx(a0)
        beq.s @done
        ori.w #4,d3
@done:
        rts

; Encode either a native pose or an upright gait and full 8-bit rotation.
; Gait codes: $400 + gait_index * 512 + ground_angle * 2 + facing.
; Eight walk frames followed by six run/haul frames fill the 13-bit field.
Mars_PackTailsPose:
        jsr (Combi_TestTails).l
        bne.s @ordinary
        jmp (Combi_PackClonePose).l
@ordinary:
        moveq #0,d0
        btst #2,d3
        beq.s @checkAngle
        move.w #$4000,d0
@checkAngle:
        movea.w d0,a4
        tst.b obAngle(a0)
        beq.s @plain
        btst #1,obStatus(a0)
        bne.s @plain
        tst.b obAnim(a0)
        beq.s @gait
        cmpi.b #id_Run,obAnim(a0)
        beq.s @gait
        cmpi.b #$1F,obAnim(a0)
        bne.s @plain
@gait:
        cmpi.w #$E,d2
        blo.s @plain
        cmpi.w #$16,d2
        blo.s @walk
        cmpi.w #$2E,d2
        blo.s @plain
        cmpi.w #$34,d2
        bhs.s @plain
        subi.w #$26,d2
        bra.s @rotation
@walk:
        subi.w #$E,d2
@rotation:
        lsl.w #8,d2
        add.w d2,d2
        addi.w #$400,d2
        moveq #0,d0
        move.b obAngle(a0),d0
        add.w d0,d0
        andi.w #1,d3
        or.w d3,d0
        or.w d0,d2
        btst #12,d2
        beq.s @done
        move.w a4,d0
        ori.w #$8000,d0
        movea.w d0,a4
@done:
        rts
@plain:
        andi.w #3,d3
        lsl.w #8,d3
        or.w d3,d2
        rts

Mars_TailFrameIDs:
        incbin "32x/generated/tail-frame-ids.bin"
        even

        include "32x/objects68k.asm"

; Predict the poses uploaded by the upcoming VBlank, matching its native script.
Mars_AnimationPoses:
        moveq #0,d3
        moveq #0,d1
        move.b (v_lani0_frame+0).w,d1
        cmpi.b #1,(v_lani0_frame+1).w
        ble.s @next0
        subq.w #1,d1
@next0:
        move.b @poses0(pc,d1.w),d1
        or.b d1,d3
        moveq #0,d1
        move.b (v_lani0_frame+2).w,d1
        cmpi.b #1,(v_lani0_frame+3).w
        ble.s @next1
        subq.w #1,d1
@next1:
        move.b @poses1(pc,d1.w),d1
        or.b d1,d3
        moveq #0,d1
        move.b (v_lani0_frame+4).w,d1
        cmpi.b #1,(v_lani0_frame+5).w
        ble.s @next2
        subq.w #1,d1
@next2:
        move.b @poses2(pc,d1.w),d1
        or.b d1,d3
        moveq #0,d1
        move.b (v_lani0_frame+6).w,d1
        cmpi.b #1,(v_lani0_frame+7).w
        ble.s @next3
        subq.w #1,d1
@next3:
        move.b @poses3(pc,d1.w),d1
        or.b d1,d3
        lsl.w #8,d3
        rts
@poses0: dc.b 0,1,2,0,0
@poses1: dc.b 0,4,8,0,0
@poses2: dc.b 0,16,32,16,0
@poses3: dc.b 0,64,128,64,0
        even

 ; Low stage word is waterline+1; zero disables the MM2 compositor.
Mars_WaterFlags:
        tst.b (f_water).w
        beq.s @done
        move.w (v_waterpos1).w,d0
        sub.w (v_screenposy).w,d0
        bpl.s @positive
        moveq #0,d0
@positive:
        cmpi.w #224,d0
        bls.s @clamped
        move.w #224,d0
@clamped:
        addq.w #1,d0
        or.w d0,d2
@done: rts
        include "32x/rom-dma68k.asm"
        objend ; resume physical layout before sonic.asm boot padding
