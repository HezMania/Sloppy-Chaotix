; Experimental native VDP command capture. Disabled unless the selected backend
; explicitly begins a slot. Records own every byte; no live DMA pointers survive.
CBMD_Active equ $FF7D00
CBMD_Cursor equ $FF7D04
CBMD_Limit equ $FF7D08
CBMD_Slot equ $FF7D0C
CBMD_Stride equ $FF7D10
CBMD_Stream equ $FF7D14
CBMD_Error equ $FF7D18
CBMD_Count equ $FF7D1A
CBMD_TestEnable equ $FF7D7E
CBMD_MainInProgress equ $FF7D78
CBMD_MainEnable equ $FF7D79

; a0 = audited4608-byte slot. The sealed GPU prefix remains untouched;
; MD commands begin at BPN_MDStreamOffset, independently of GPU receipt.
BP_MD_Begin:
 movem.l d0/a0,-(sp)
 move.l a0,(CBMD_Slot).l
 clr.w $12(a0) ; Frame-owned final legacy DMA register literals.
 lea BPN_MDStreamOffset(a0),a0
 move.l a0,(CBMD_Cursor).l
 adda.w #BPN_SlotBytes-BPN_MDStreamOffset,a0
 move.l a0,(CBMD_Limit).l
 move.w #2,(CBMD_Stride).l
 clr.l (CBMD_Stream).l
 clr.w (CBMD_Error).l
 move.w #$4D44,(CBMD_Active).l
 bsr.w CBMD_FlushWorldMode
 movem.l (sp)+,d0/a0
 rts
BP_MD_End:
 addq.w #1,(CBMD_Count).l
 movem.l d0/a0,-(sp)
 clr.w (CBMD_Active).l
 movea.l (CBMD_Slot).l,a0
 move.l (CBMD_Cursor).l,d0
 sub.l a0,d0
 move.w d0,$C(a0)
 move.w (v_vdp_buffer2).w,$14(a0)
 movem.l (sp)+,d0/a0
 rts

; Capture entry used by the same-frame comparison only. Production lifecycle
; will call BP_MD_Begin directly after binding the immutable GPU descriptor.
CBMD_VBlankBegin:
 ; Persistent ownership, not scene/mode eligibility, protects an interrupted
 ; main stream. Ordinary chunks cannot activate this guard by coincidental data.
 cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 bne.s @unowned
 tst.b (CBMD_MainInProgress).l
 bne.w CBMD_Mode2Begin
 cmpi.b #id_Level,(v_gamemode).w
 bne.s @done
 cmpi.w #2,(BPN_Mode).l
 beq.w CBMD_Mode2Begin
 bra.s @scene
@unowned:
 cmpi.b #id_Level,(v_gamemode).w
 bne.s @done
@scene:
 tst.b (v_egg_encounter).w
 beq.s @done
 cmpi.b #7,(v_egg_encounter).w
 bhi.s @done
@custom:
 clr.w (CBMD_Active).l
 cmpi.b #1,(CBMD_TestEnable).l
 bne.s @done
 cmpi.b #8,(v_vbla_routine).w
 bne.s @done
@start:
 movem.l a0,-(sp)
 lea ($FF3C00).l,a0
 bsr.w BP_MD_Begin
 movem.l (sp)+,a0
@done:rts
CBMD_VBlankEnd:
 bsr.w CBMD_CheckActive
 bne.s @done
 tst.b (CBMD_MainInProgress).l
 bne.s @done
 jsr (BPN_MainCaptureEnabled).l
 beq.s @done ; IRQ never seals a main-owned producer stream.
 bsr.w BP_MD_End
 movem.l a0,-(sp)
 movea.l (CBMD_Slot).l,a0
 cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 bne.s @sameFrame
 cmpi.w #2,(BPN_Mode).l
 bne.s @sameFrame
 jsr (BPN_EndCapture).l
 clr.l (BPN_CaptureSlot).l
 bra.s @finished
@sameFrame:
 bsr.w BP_MD_Replay
@finished:
 movem.l (sp)+,a0
@done:rts

; a0 payload, d1 even byte length, d2 exact VDP write command, d3 stride.
CBMD_Capture:
 movem.l d0-d4/a0-a2,-(sp)
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
 movea.l (CBMD_Cursor).l,a1
 movea.l a1,a2
 moveq #0,d0
 move.w d1,d0
 adda.l d0,a2
 addq.l #8,a2
 cmpa.l a1,a2
 blo.s @overflow ; reject32-bit wrap for sign-extended native RAM aliases
 cmpa.l (CBMD_Limit).l,a2
 bhi.s @overflow
 move.w d1,(a1)+
 move.w d3,(a1)+
 move.l d2,(a1)+
 move.w d1,d4
 lsr.w #1,d4
 move.w d4,d0
 lsr.w #3,d4
 beq.s @tail
 subq.w #1,d4
@copy16:
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 dbf d4,@copy16
@tail:
 andi.w #7,d0
 beq.s @copied
 subq.w #1,d0
@copyWord:move.w (a0)+,(a1)+
 dbf d0,@copyWord
@copied:
 ; Preserve the original LSR/initial SUBQ's outgoing X, including odd callers.
 move.w d1,d4
 lsr.w #1,d4
 beq.s @cursor
 subq.w #1,d4
@cursor:
 move.l a1,(CBMD_Cursor).l
 bra.s @done
@overflow:st (CBMD_Error).l
@done:movem.l (sp)+,d0-d4/a0-a2
 rts

; Register writes are ordered records too (length=$FFFF, low command word).
CBMD_Register:
 move.w sr,-(sp)
 movem.l d1-d3/a0,-(sp)
 bsr.w CBMD_CheckActive
 bne.s @direct
 movea.l (CBMD_Cursor).l,a0
 move.l a0,d1
 addq.l #8,d1
 cmp.l (CBMD_Limit).l,d1
 bhi.s @overflow
 move.w #$FFFF,(a0)+
 clr.w (a0)+
 clr.w (a0)+
 move.w d0,(a0)+
 move.l a0,(CBMD_Cursor).l
 bra.s @done
@overflow:st (CBMD_Error).l
 bra.s @done
@direct:move.w d0,(vdp_control_port).l
@done:movem.l (sp)+,d1-d3/a0
 move.w (sp)+,ccr
 tst.w d0 ; Original MOVE.W preserves X and sets NZVC from the value.
 rts
CBMD_Stride80:
 move.w #$80,(CBMD_Stride).l
 move.w #$8F80,d0
 bra.w CBMD_Register
CBMD_Stride02:
 move.w #2,(CBMD_Stride).l
 move.w #$8F02,d0
 bra.w CBMD_Register

; Shared terrain DMA hook. Return Z=1 only while capture owns the operation.
CBMD_TryVRAM:
 bsr.w CBMD_CheckActive
 bne.s @done
 movem.l d0-d3,-(sp)
 bsr.w CBMD_NoteDMA
 moveq #0,d3
 move.w (CBMD_Stride).l,d3
 move.w d2,d0
 andi.w #$3FFF,d0
 ori.w #$4000,d0
 swap d0
 rol.w #2,d2
 andi.w #3,d2
 move.w d2,d0
 move.l d0,d2
 ori.w #$80,d0
 move.w d0,(v_vdp_buffer2).w ; Preserve the original DMA command latch side effect.
 bsr.w CBMD_Capture
 movem.l (sp)+,d0-d3
 bsr.w CBMD_CheckActive
@done:rts

; a0 slot; replay bounded records in their original order. The initial
; replay uses DMA from the owned resident slot, preserving address/stride.
BP_MD_Replay:
 movem.l d0-d5/a0-a3,-(sp)
 move.w (v_vdp_buffer2).w,-(sp) ; newer producer owns the live software latch
 stopZ80
 waitZ80
 movea.l a0,a1
 movea.l a0,a2
 adda.w $C(a0),a2
 lea BPN_MDStreamOffset(a0),a0
 lea (vdp_control_port).l,a3
@next:
 cmpa.l a2,a0
 bhs.w @done
 move.w (a0)+,d4
 move.w (a0)+,d0
 move.l (a0)+,d2
 cmpi.w #$FFFF,d4
 beq.w @reg
 ori.w #$8F00,d0
 move.w d0,(a3)
 tst.w d4
 beq.w @next
 move.w d4,d1
 lsr.w #1,d1
 move.w d1,d0
 andi.w #$FF,d0
 ori.w #$9300,d0
 move.w d0,(a3)
 lsr.w #8,d1
 ori.w #$9400,d1
 move.w d1,(a3)
 move.l a0,d3
 lsr.l #1,d3
 move.w d3,d0
 andi.w #$FF,d0
 ori.w #$9500,d0
 move.w d0,(a3)
 lsr.l #8,d3
 move.w d3,d0
 andi.w #$FF,d0
 ori.w #$9600,d0
 move.w d0,(a3)
 lsr.l #8,d3
 andi.w #$7F,d3
 ori.w #$9700,d3
 move.w d3,(a3)
 move.l d2,d0
 swap d0
 move.w d0,(a3)
 ori.w #$80,d2
 move.w d2,(v_vdp_buffer2).w
 move.w (v_vdp_buffer2).w,(a3)
 adda.w d4,a0
 bra.w @next
@reg:move.w d2,(a3)
 bra.w @next
@done:
 move.w #$8F02,(a3)
 movea.l a1,a0
 bsr.w CBMD_RestoreDMA
 move.w (sp)+,(v_vdp_buffer2).w
 startZ80
 movem.l (sp)+,d0-d5/a0-a3
 rts
CBMD_VSRAM:
 ; Ordinary scenes keep the original direct four-byte VBlank transaction.
 ; No capture owner can exist for encounter0; avoid the boss stream builder.
 tst.b (v_egg_encounter).w
 bne.s @boss
 move.l #$40000010,(vdp_control_port).l
 move.l (v_scrposy_dup).w,(vdp_data_port).l
 rts
@boss:
 movem.l d0-d3/a0-a1,-(sp)
 move.l (v_scrposy_dup).w,-(sp)
 movea.l sp,a0
 moveq #4,d1
 bsr.w CBMD_ColumnScrollEnabled
 bne.s @write
 cmpi.b #$C,(CB_CameraProxy+$1F).w
 beq.s @columns
 cmpi.b #4,(CB_CameraProxy+$1F).w
 beq.s @plane
 cmpi.b #8,(CB_CameraProxy+$1F).w
 bne.s @write
 move.w #$8B03,d0
 bra.s @mode
@plane:
 move.w #$8B00,d0
@mode:
 bsr.w CBMD_Register
 clr.b (CB_CameraProxy+$1E).w
 bra.s @write
@columns:
 move.w #$8B04,d0
 bsr.w CBMD_Register
 clr.b (CB_CameraProxy+$1E).w
 lea (CB_VScrollRAM).w,a0
 moveq #80,d1
@write:
 move.l #$40000010,d2
 moveq #2,d3
 bsr.w CBMD_CheckActive
 bne.s @direct
 bsr.w CBMD_Capture
 bra.s @done
@direct:
 move.l d2,(vdp_control_port).l
 move.w d1,d0
 lsr.w #2,d0
 subq.w #1,d0
 lea (vdp_data_port).l,a1
@long:move.l (a0)+,(a1)
 dbf d0,@long
@done:
 addq.l #4,sp
 movem.l (sp)+,d0-d3/a0-a1
 rts
CBMD_Palette:
 movem.l d0-d3/a0,-(sp)
 lea (v_pal_dry).w,a0
 tst.b (f_wtr_state).w
 beq.s @source
 lea (v_pal_water).w,a0
@source:
 move.w #$80,d1
 bsr.w CBMD_NoteDMA
 move.l #$C0000000,d2
 moveq #2,d3
 move.w #$80,(v_vdp_buffer2).w
 bsr.w CBMD_Capture
 movem.l (sp)+,d0-d3/a0
 lea (vdp_control_port).l,a5
 rts
CBMD_HInt:
 move.w d0,-(sp)
 move.w (v_hbla_hreg).w,d0
 bsr.w CBMD_Register
 move.w (sp)+,d0
 rts
CBMD_HScroll:
 movem.l d0-d3/a0-a1,-(sp)
 lea (v_hscrolltablebuffer).w,a0
 move.w #$380,d1
 move.w #vram_hscroll,d2
 ; Only an owned main producer may omit a table already sealed in this epoch.
 tst.b (CBMD_MainInProgress).l
 beq.s @full
 jsr (CB_BBZHScrollEligible).l
 bne.s @full
 lea (CB_BBZGeneratedHScroll).l,a1
 cmpi.w #CB_BBZScrollKeyMagic,6(a1)
 bne.s @full
 move.w (BPN_Epoch).l,d0
 cmp.w (a1),d0
 bne.s @full
 move.l (a1),d0
 cmp.l 8(a1),d0
 bne.s @full
 move.l 4(a1),d0
 cmp.l 12(a1),d0
 bne.s @full
 ; Retain the original DMA completion literals and software command latch.
 jsr (CB_BBZReuseHScrollDMA).l
 bra.s @done
@full:
 cmpi.b #id_CTZ,(v_zone).w
 bhs.s @upload
 cmpi.b #id_AA,(v_zone).w
 blo.s @upload
 moveq #4,d1
@upload:
 move.w #vram_hscroll,d2
 jsr (BBZ_UploadArt).l
@done:
 movem.l (sp)+,d0-d3/a0-a1
 rts
CBMD_SonicArt:
 movem.l d0-d3/a0,-(sp)
 lea (v_sgfx_buffer).w,a0
 move.w #$2E0,d1
 move.w #vram_sonic,d2
 jsr (BBZ_UploadArt).l
 movem.l (sp)+,d0-d3/a0
 rts
; Sequential direct-port producers (Nemesis DPLC and debug text) own one
; contiguous record instead of storing mutable decoder/output pointers.
CBMD_StreamControl:
 bsr.w CBMD_CheckActive
 beq.s CBMD_StreamBegin
 move.l d0,(a4)
 rts
CBMD_StreamBegin:
 movem.l d1/a0,-(sp)
 movea.l (CBMD_Cursor).l,a0
 move.l a0,d1
 addq.l #8,d1
 cmp.l (CBMD_Limit).l,d1
 bhi.s @overflow
 move.l a0,(CBMD_Stream).l
 clr.w (a0)+
 move.w #2,(a0)+
 move.l d0,(a0)+
 move.l a0,(CBMD_Cursor).l
 bra.s @done
@overflow:st (CBMD_Error).l
 clr.l (CBMD_Stream).l
@done:movem.l (sp)+,d1/a0
 rts
CBMD_StreamD0:
 movem.l d1/a0-a1,-(sp)
 movea.l (CBMD_Stream).l,a0
 move.l a0,d1
 beq.s @done
 movea.l (CBMD_Cursor).l,a1
 move.l a1,d1
 addq.l #4,d1
 cmp.l (CBMD_Limit).l,d1
 bhi.s @overflow
 move.l d0,(a1)+
 move.l a1,(CBMD_Cursor).l
 addq.w #4,(a0)
 bra.s @done
@overflow:st (CBMD_Error).l
@done:movem.l (sp)+,d1/a0-a1
 rts
CBMD_NemD4:
 move.w sr,-(sp)
 bsr.w CBMD_CheckActive
 bne.s @direct
 move.l d0,-(sp)
 move.l d4,d0
 bsr.s CBMD_StreamD0
 move.l (sp)+,d0
 move.w (sp)+,ccr
 tst.l d4
 rts
@direct:
 move.w (sp)+,ccr
 move.l d4,(a4)
 rts
CBMD_NemD2:
 move.w sr,-(sp)
 bsr.w CBMD_CheckActive
 bne.s @direct
 move.l d0,-(sp)
 move.l d2,d0
 bsr.s CBMD_StreamD0
 move.l (sp)+,d0
 move.w (sp)+,ccr
 tst.l d2
 rts
@direct:
 move.w (sp)+,ccr
 move.l d2,(a4)
 rts

; Queue RAM aliases native chunks outside the audited boss scenes. Never
; write it or accept a coincidental chunk word as ownership in ordinary levels.
CBMD_CheckActive:
 cmpi.w #$4D44,(CBMD_Active).l
 bne.s @done
 cmpi.b #id_Level,(v_gamemode).w
 bne.s @done
 tst.b (v_egg_encounter).w
 beq.s @inactive
 cmpi.b #7,(v_egg_encounter).w
 bhi.s @done
@owned:
 cmpi.b #1,(CBMD_TestEnable).l
 beq.s @done ; Explicit same-frame correctness oracle owns its local slot.
 cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 rts
@inactive:
 cmpi.b #1,(v_egg_encounter).w
@done:rts

; These are immutable register values, not deferred memory reads. The DMA
; engine advances only source low16; the original high bank stays unchanged.
CBMD_NoteDMA:
 movem.l d0-d2/a1,-(sp)
 movea.l (CBMD_Slot).l,a1
 move.l a0,d0
 lsr.l #1,d0
 move.l d0,d2
 swap d2
 andi.w #$7F,d2
 move.w d2,$10(a1)
 move.w d1,d2
 lsr.w #1,d2
 add.w d2,d0
 move.w d0,$E(a1)
 move.w #1,$12(a1)
 movem.l (sp)+,d0-d2/a1
 rts
CBMD_RestoreDMA:
 tst.w $12(a0)
 beq.s @done
 move.w #$9300,(a3)
 move.w #$9400,(a3)
 move.w $E(a0),d0
 andi.w #$FF,d0
 ori.w #$9500,d0
 move.w d0,(a3)
 move.w $E(a0),d0
 lsr.w #8,d0
 ori.w #$9600,d0
 move.w d0,(a3)
 move.w $10(a0),d0
 ori.w #$9700,d0
 move.w d0,(a3)
@done:rts

CBMD_Mode2Begin:
 cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 bne.w CBMD_Mode2Unowned
 movem.l d0/a0,-(sp)
 move.w ($A1518A).l,d0
 andi.w #1,d0
 jsr (BPN_CommitPhysical).l
 tst.b (CBMD_MainInProgress).l
 bne.s @done
 jsr (BPN_MainCaptureEnabled).l
 beq.s @done ; Physical replay may interrupt capture without touching its cursor.
 clr.w (CBMD_Active).l
 tst.b (v_egg_encounter).w
 beq.s @done
 cmpi.b #7,(v_egg_encounter).w
 bhi.s @done
@scene:
 cmpi.b #8,(v_vbla_routine).w
 bne.s @done
 jsr (BPN_SelectCaptureSlot).l
 movea.l (BPN_CaptureSlot).l,a0
 move.l a0,d0
 beq.s @done
 btst #3,BPN_State+1(a0) ; GPU may start early; native SAT/scroll must be sealed.
 beq.s @done
 bsr.w BP_MD_Begin
@done:movem.l (sp)+,d0/a0
 rts
CBMD_Mode2Unowned:
 rts
; Z=1 means no current visual producer owns this blank: input/music only.
CBMD_ShouldHold:
 cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 bne.s @done
 tst.b (CBMD_MainInProgress).l
 bne.s @mainHold
 cmpi.b #id_Level,(v_gamemode).w
 bne.s @done
 cmpi.w #2,(BPN_Mode).l
 bne.s @done
 jsr (BPN_MainCaptureEnabled).l
 beq.s @done ; Main owns all visual producers, including while Active is set.
 bsr.w CBMD_CheckActive
 eori #4,ccr
@done:rts
@mainHold:
 ori #4,ccr ; Z=1: only physical input/music/commit may run in this IRQ.
 rts
; Experimental full-plane horizontal scroll for proven-uniform SSZ/CTTZ only.
; Kai retains its source vertical-column mode contract and is excluded here.
CBMD_FullPlaneTest equ $FF7D7C
CBMD_WantsFullPlane:
 cmpi.b #id_Level,(v_gamemode).w
 bne.s @done
 cmpi.b #5,(v_egg_encounter).w
 bne.s @done
@custom:
 cmpi.b #1,(CBMD_FullPlaneTest).l
 beq.s @done
 bra.w CBMD_OwnedScroll
@done:rts
CBMD_UpdateHScrollMode:
 cmpi.b #id_Level,(v_gamemode).w
 bne.s @done
 cmpi.b #5,(v_egg_encounter).w
 bne.s @done
@custom:
 move.w d0,-(sp)
 bsr.s CBMD_WantsFullPlane
 bne.s @lines
 move.w #$8B00,d0
 bra.s @write
@lines:
 move.w #$8B03,d0
@write:
 bsr.w CBMD_Register
 move.w (sp)+,d0
 bsr.w CBMD_WantsFullPlane
@done:rts
CBMD_HScrollSingle:
 movem.l d0-d3/a0,-(sp)
 lea (v_hscrolltablebuffer).w,a0
 moveq #4,d1
 move.w #vram_hscroll,d2
 jsr (BBZ_UploadArt).l
 movem.l (sp)+,d0-d3/a0
 rts

; Source dispatcher offsets: $04=full H/global V, $08=line H/global V,
; $0C=full H/column V.
; The20 source VSRAM longs are copied into the owned MD slot before callbacks
; can mutate them for the next simulation frame.
CBMD_KaiScrollTest equ $FF7D7B
CBMD_KaiScrollEnabled:
 cmpi.b #id_Level,(v_gamemode).w
 bne.s @done
 cmpi.b #7,(v_egg_encounter).w
 bne.s @done
 cmpi.b #1,(CBMD_KaiScrollTest).l
 beq.s @done
 bra.w CBMD_OwnedScroll
@done:rts
CBMD_UseKaiColumns:
 bsr.w CBMD_ColumnScrollEnabled
 bne.s @done
 cmpi.b #4,(CB_CameraProxy+$1F).w
 beq.s @done
 cmpi.b #$C,(CB_CameraProxy+$1F).w
@done:rts

CBMD_SSZScrollTest equ $FF7D7A
CBMD_SSZCounters equ $FF7D40
CBMD_SSZLastUpdate equ $FF7D48
CBMD_SSZInitialized equ $FF7D4A
CBMD_ColumnScrollEnabled:
 cmpi.b #id_Level,(v_gamemode).w
 bne.s @done
 cmpi.b #6,(v_egg_encounter).w
 beq.s @done
 cmpi.b #3,(v_egg_encounter).w
 bne.s @kai
 cmpi.b #1,(CBMD_SSZScrollTest).l
 beq.s @done
 bra.w CBMD_OwnedScroll
@kai:
 bra.w CBMD_KaiScrollEnabled
@done:rts

; Retail loc_8883C6/sub_888422. Four autonomous BG column counters and the
; exact20-column selector from unk_9BC872; one tick per native simulation.
CBMD_SSZColumns:
 movem.l d0-d3/a0-a2,-(sp)
 cmpi.b #3,(v_egg_encounter).w
 bne.w @done
 bsr.w CBMD_ColumnScrollEnabled
 bne.w @done
 lea (CBMD_SSZCounters).l,a0
 tst.w (CBMD_SSZInitialized).l
 bne.s @tick
 clr.l (a0)
 clr.l 4(a0)
 move.w (v_framecount).w,d0
 subq.w #1,d0
 move.w d0,(CBMD_SSZLastUpdate).l
 move.w #1,(CBMD_SSZInitialized).l
 move.w #$10C,(CB_CameraProxy+$1E).w
@tick:
 move.w (v_framecount).w,d0
 cmp.w (CBMD_SSZLastUpdate).l,d0
 beq.s @columns
 move.w d0,(CBMD_SSZLastUpdate).l
 subq.w #1,(a0)
 subq.w #2,2(a0)
 subq.w #3,4(a0)
 subq.w #4,6(a0)
@columns:
 lea (CB_VScrollRAM).w,a1
 lea (CBMD_SSZColumnSelectors).l,a2
 move.w (v_screenposy).w,d2
 moveq #19,d3
@column:
 move.w d2,(a1)+
 moveq #0,d0
 move.b (a2)+,d0
 move.w (a0,d0.w),(a1)+
 dbf d3,@column
@done:
 movem.l (sp)+,d0-d3/a0-a2
 rts
CBMD_SSZColumnSelectors:
 dc.b 6,6,6,6,6,6,0,0,0,0,4,4,4,4,4,4,2,2,2,2
 even


; MM animation records contain exact VDP DMA-register words followed by the
; destination command. Decode the source/count while the atlas is resident,
; then capture owned bytes rather than executing the live command early.
CBMD_MMCommand:
 bsr.w CBMD_CheckActive
 bne.w @done
 movem.l d0-d4/a0,-(sp)
 moveq #0,d1
 move.b 1(a4),d1
 moveq #0,d0
 move.b 3(a4),d0
 lsl.w #8,d0
 or.w d0,d1
 add.w d1,d1
 moveq #0,d0
 move.b 9(a4),d0
 andi.w #$7F,d0
 swap d0
 moveq #0,d4
 move.b 7(a4),d4
 lsl.w #8,d4
 or.l d4,d0
 move.b 5(a4),d0
 add.l d0,d0
 movea.l d0,a0
 bsr.w CBMD_NoteDMA
 move.l 10(a4),d2
 andi.l #$FFFFFF7F,d2
 moveq #0,d3
 move.w (CBMD_Stride).l,d3
 move.w 12(a4),(v_vdp_buffer2).w
 bsr.w CBMD_Capture
 movem.l (sp)+,d0-d4/a0
 bsr.w CBMD_CheckActive
@done:rts

; World computes its shadow/highlight mode during simulation. In the owned
; backend that register belongs to the same immutable frame as its camera.
CBMD_WorldModeValue equ $FF7D1C
CBMD_WorldModeValid equ $FF7D1E
CBMD_WorldMode:
 cmpi.b #6,(v_egg_encounter).w
 bne.s @ownership
 btst #0,(CB_CameraProxy+$3F).w
 bne.s @ownership ; Source column attack owns mode $0C until it releases bit0.
 cmpi.b #8,(CB_CameraProxy+$1F).w
 beq.s @ownership
 move.w #$108,(CB_CameraProxy+$1E).w
@ownership:
 cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 bne.s @direct
 cmpi.w #2,(BPN_Mode).l
 bne.s @direct
 move.w d0,(CBMD_WorldModeValue).l
 move.w #$574D,(CBMD_WorldModeValid).l
 tst.w d0
 rts
@direct:
 move.w d0,(vdp_control_port).l
 clr.w (CBMD_WorldModeValid).l
 tst.w d0
 rts
CBMD_FlushWorldMode:
 cmpi.w #$574D,(CBMD_WorldModeValid).l
 bne.s @done
 move.w d0,-(sp)
 move.w (CBMD_WorldModeValue).l,d0
 bsr.w CBMD_Register
 clr.w (CBMD_WorldModeValid).l
 move.w (sp)+,d0
@done:rts

; The explicit owned backend selects the original source scroll contract even
; without a separate manual experiment byte. No ordinary level reads Mode RAM.
CBMD_OwnedScroll:
 cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 bne.s @done
 cmpi.w #2,(BPN_Mode).l
@done:rts

; Scroll behavior belongs to the configured scene, not its presentation
; backend. Retain it through a same-level pause/debug drain.
CBMD_ClearSceneScroll:
 clr.b (CBMD_FullPlaneTest).l
 clr.b (CBMD_KaiScrollTest).l
 clr.b (CBMD_SSZScrollTest).l
 rts
CBMD_PinSceneScroll:
 cmpi.b #3,(v_egg_encounter).w
 beq.s @ssz
 cmpi.b #5,(v_egg_encounter).w
 beq.s @cttz
 cmpi.b #7,(v_egg_encounter).w
 bne.s @done
 move.b #1,(CBMD_KaiScrollTest).l
 rts
@ssz:
 move.b #1,(CBMD_SSZScrollTest).l
 rts
@cttz:
 move.b #1,(CBMD_FullPlaneTest).l
@done:rts

; Diagnostic custom-arena producer extraction. No VDP or Z80 bus ownership is
; taken: each visual writer below routes to owned RAM while capture is active.
; Physical commit/input/music stay in IRQ, which must not begin/end this stream.
CBMD_MainCapture:
 jsr (BPN_MainCaptureEnabled).l
 bne.w CBMD_MainDone
 movem.l d0-a6,-(sp)
 jsr (BPN_SelectCaptureSlot).l ; Also drains a sealed producer at opt-in handoff.
 movea.l (BPN_CaptureSlot).l,a0
 move.l a0,d0
 beq.w CBMD_MainRestore
 st (CBMD_MainInProgress).l
 bsr.w BP_MD_Begin
 tst.b (f_endactbonus).w
 beq.s CBMD_MainSupported
 move.w #3,(CBMD_Error).l ; Native bonus HUD still has direct port writers.
 bra.w CBMD_MainSeal
CBMD_MainSupported:
 move.w #1,(f_hbla_pal).w
CBMD_MainProduce:
 bsr.w CBMD_VSRAM
 jsr (BBZ_AnimateEarly).l
 bsr.w CBMD_Palette
 bsr.w CBMD_HInt
 jsr (Level_UploadHScroll).l
 jsr (Mars_UploadSprites).l
 tst.b (f_sonframechg).w
 beq.s CBMD_MainSonicReady
 bsr.w CBMD_SonicArt
 clr.b (f_sonframechg).w
CBMD_MainSonicReady:
 bsr.w CBMD_PlayerArt
 movem.l (v_screenposx).w,d0-d7
 movem.l d0-d7,(v_screenposx_dup).w
 jsr (CB_PublishTerrainCamera).l
 movem.l (v_fg_scroll_flags).w,d0-d1
 movem.l d0-d1,(v_fg_scroll_flags_dup).w
 jsr (Demo_Time).l
CBMD_MainSeal:
 bsr.w BP_MD_End
 movea.l (CBMD_Slot).l,a0
 jsr (BPN_EndCapture).l
 ; EndCapture publishes MDReady exactly when Error=0. Never cache a failure.
 tst.w (CBMD_Error).l
 bne.s @notSealed
 jsr (CB_BBZHScrollEligible).l
 bne.s @notSealed
 lea (CB_BBZGeneratedHScroll).l,a1
 cmpi.w #CB_BBZScrollKeyMagic,6(a1)
 bne.s @notSealed
 move.w (BPN_Epoch).l,d0
 cmp.w (a1),d0
 bne.s @notSealed
 cmp.w BPN_SceneEpoch(a0),d0
 bne.s @notSealed
 jsr (CB_BBZCopySealedHScrollKey).l
@notSealed:
 clr.l (BPN_CaptureSlot).l
 clr.b (CBMD_MainInProgress).l
CBMD_MainRestore:
 movem.l (sp)+,d0-a6
CBMD_MainDone:rts

; Native fallback flags are normally clear with resident32X players, but every
; set flag still owns its exact bytes and original clear-once side effect.
CBMD_PlayerArt:
 jsr (BBZ_VBlankObjects).l
 tst.b (f_dustgfx).w
 beq.s @body
 lea (v_dustgfx).w,a0
 move.w #$1C0,d1
 move.w #$BE00,d2
 jsr (BBZ_UploadArt).l
 clr.b (f_dustgfx).w
@body:
 tst.b (f_tailsgfx).w
 beq.s @tail
 lea (v_tailsgfx).w,a0
 move.w #$400,d1
 move.w #$B800,d2
 jsr (BBZ_UploadArt).l
 clr.b (f_tailsgfx).w
@tail:
 tst.b (f_tailgfx).w
 beq.s @done
 lea (v_tailgfx).w,a0
 move.w #$200,d1
 move.w #$BC00,d2
 jsr (BBZ_UploadArt).l
 clr.b (f_tailgfx).w
@done:rts
