; Dedicated arena replacement is transition-only; gameplay consumes resident RAM
; chunks/layouts and lossless native ROM row-pair dictionaries.
CB_NativeArenaConfig:
 cmpi.b #3,(v_egg_encounter).w
 beq.s @ssz
 cmpi.b #5,(v_egg_encounter).w
 beq.s @cttz
 cmpi.b #7,(v_egg_encounter).w
 beq.s @kai
 moveq #0,d0
 rts
@ssz: lea (CB_SSZ_ArenaPointers).l,a6
 moveq #1,d0
 rts
@cttz: lea (CB_CTTZ_ArenaPointers).l,a6
 moveq #1,d0
 rts
@kai: lea (CB_Kai_ArenaPointers).l,a6
 moveq #1,d0
 rts
CB_LoadNativeArena:
 movem.l d0-d7/a0-a6,-(sp)
 cmpi.b #2,(v_egg_encounter).w
 bne.s @bridgeArtReady
 jsr (CB_BBZ_LoadBridgeArt).l
@bridgeArtReady:
 bsr.w CB_NativeArenaConfig
 tst.w d0
 beq.w @done
 move.w sr,-(sp)
 ori.w #$700,sr
 movea.l (a6),a0
 cmpi.b #7,(v_egg_encounter).w
 bne.s @nemArt
 ; The complete final-stage atlas is decoded once into transition scratch.
 ; Upload before the following chunk clear reclaims FF0000..7FFF.
 lea (v_128x128).l,a1
 jsr (KosDec).l
 lea (v_128x128).l,a0
 move.w #29696,d1
 moveq #0,d2
 jsr (BBZ_UploadArt).l
 bra.s @artReady
@nemArt:
 locVRAM 0
 jsr (NemDec).l
@artReady:
 lea (v_128x128).l,a1
 moveq #0,d0
 move.w #$1FFF,d1
@clearChunks: move.l d0,(a1)+
 dbf d1,@clearChunks
 movea.l 8(a6),a0
 lea (v_128x128).l,a1
 jsr (KosDec).l
 movea.l 4(a6),a0
 lea (v_16x16).w,a1
 jsr (KosDec).l
 movea.l 12(a6),a0
 lea (v_lvllayout).w,a1
 jsr (KosDec).l
 movea.l 24(a6),a0
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
 lea (v_pal_dry_dup).w,a1
 moveq #31,d0
@palette: move.l (a0)+,(a1)+
 dbf d0,@palette
 clr.l (v_bgscreenposx).w
 clr.l (v_bgscreenposy).w
 cmpi.b #7,(v_egg_encounter).w
 bne.s @restoreSR
 bsr.w CB_KaiSeedTerrainCamera
 bsr.w CB_KaiDeformTerrain
@restoreSR:
 move.w (sp)+,sr
@done:
 movem.l (sp)+,d0-d7/a0-a6
 rts
CB_ApplyArenaCollision:
 movem.l d0/a6,-(sp)
 bsr.w CB_NativeArenaConfig
 tst.w d0
 beq.s @done
 move.l 16(a6),(v_collindex).w
 move.l 20(a6),(v_collindex2).w
@done:
 movem.l (sp)+,d0/a6
 rts
CB_OverrideRowSet:
 cmpi.b #7,(v_egg_encounter).w
 beq.s @kai
 cmpi.b #3,(v_egg_encounter).w
 beq.s @ssz
 cmpi.b #5,(v_egg_encounter).w
 bne.s @done
 lea (CB_CTTZ_Rows).l,a2
 rts
@ssz: lea (CB_SSZ_Rows).l,a2
 rts
@kai: lea (CB_Kai_Rows).l,a2
@done: rts
CB_DeformNativeArena:
 cmpi.b #7,(v_egg_encounter).w
 beq.w CB_KaiDeformTerrain
 jsr (CBMD_SSZColumns).l
 ; Foreground uses ordinary Sonic camera bounds. These original replacement
 ; backgrounds have a fixed source origin, independent of level-5 parallax.
 lea (v_hscrolltablebuffer).w,a1
 move.w (v_screenposx).w,d0
 neg.w d0
 swap d0
 clr.w d0
 jsr (CBMD_WantsFullPlane).l
 beq.s @singleLine
 jsr (CBMD_UseKaiColumns).l
 bne.s @allLines
@singleLine:
 move.l d0,(a1)
 lea 896(a1),a1
 move.w #$FFFF,d1
 bra.s @filled
@allLines:
 move.w #27,d1
@line:
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 dbf d1,@line
@filled:
 clr.l (v_bgscreenposx).w
 clr.l (v_bgscreenposy).w
 rts

; The retail Kai fight pans the MD terrain independently of the camera used
; for the players and32X objects. Keep those two coordinate spaces separate.
CB_KaiSeedTerrainCamera:
 move.w (v_screenposx).w,d0
 addi.w #$200,d0
 cmpi.w #$280,d0
 bge.s @xMin
 move.w #$280,d0
@xMin:
 cmpi.w #$3A0,d0
 ble.s @xMax
 move.w #$3A0,d0
@xMax:
 move.w d0,(CB_CameraProxy).w
 clr.w (CB_CameraProxy+2).w
 move.w (v_screenposy).w,d0
 subi.w #$E0,d0
 bpl.s @yMin
 moveq #0,d0
@yMin:
 cmpi.w #$230,d0
 ble.s @yMax
 move.w #$230,d0
@yMax:
 move.w d0,(CB_CameraProxy+$10).w
 clr.w (CB_CameraProxy+$12).w
 bsr.w CB_KaiCopyTerrainCamera
 move.l (CB_TerrainScroll).w,(CB_TerrainPrevious).w
 move.l (CB_TerrainScroll+4).w,(CB_TerrainPrevious+4).w
 st (CB_TerrainInitialized).w
 rts
CB_KaiCopyTerrainCamera:
 move.l (CB_CameraProxy).w,(CB_TerrainScroll).w
 move.l (CB_CameraProxy+$10).w,(CB_TerrainScroll+4).w
 rts
CB_KaiDeformTerrain:
 bsr.s CB_KaiCopyTerrainCamera
 clr.w (v_fg_scroll_flags).w
 tst.b (CB_TerrainInitialized).w
 beq.s @remember
 move.w (CB_TerrainPrevious).w,d0
 move.w (CB_TerrainScroll).w,d1
 eor.w d1,d0
 btst #4,d0
 beq.s @vertical
 cmp.w (CB_TerrainPrevious).w,d1
 blt.s @left
 bset #3,(v_fg_scroll_flags).w
 bra.s @vertical
@left:
 bset #2,(v_fg_scroll_flags).w
@vertical:
 move.w (CB_TerrainPrevious+4).w,d0
 move.w (CB_TerrainScroll+4).w,d1
 eor.w d1,d0
 btst #4,d0
 beq.s @remember
 cmp.w (CB_TerrainPrevious+4).w,d1
 blt.s @up
 bset #1,(v_fg_scroll_flags).w
 bra.s @remember
@up:
 bset #0,(v_fg_scroll_flags).w
@remember:
 move.l (CB_TerrainScroll).w,(CB_TerrainPrevious).w
 move.l (CB_TerrainScroll+4).w,(CB_TerrainPrevious+4).w
 st (CB_TerrainInitialized).w
 move.w (CB_TerrainScroll+4).w,(v_scrposy_dup).w
 move.w (CB_TerrainScroll).w,(v_scrposx_dup).w
 lea (v_hscrolltablebuffer).w,a1
 move.w (CB_TerrainScroll).w,d0
 neg.w d0
 swap d0
 clr.w d0
 move.w #27,d1
@line:
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 dbf d1,@line
 clr.l (v_bgscreenposx).w
 clr.l (v_bgscreenposy).w
 rts
CB_PublishTerrainCamera:
 cmpi.b #7,(v_egg_encounter).w
 bne.s @done
 move.l (CB_TerrainScroll).w,(v_screenposx_dup).w
 move.l (CB_TerrainScroll+4).w,(v_screenposx_dup+4).w
@done:rts
