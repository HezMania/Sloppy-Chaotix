; Shared integration for standalone Chaotix encounters.
CB_PaletteRAM: equ $FFFF9D00
CB_PaletteHigh: equ $FFFF9CC0 ; source colors128..159, encounter-exclusive
CB_GeometryIDs: equ $FFFF9C80
CB_PalettePending: equ $FFFF9CA0
CB_ResourceMode: equ $FFFF9CB4 ; pending bitmap now owns9CA0..9CB3
CB_GeometryScratch: equ $FFFF9E00
CB_TerrainScroll: equ $FFFFA260 ; native-format MD terrain camera,8bytes
CB_TerrainPrevious: equ $FFFFA268 ; previous MD camera,8bytes
CB_TerrainInitialized: equ $FFFFA270
CB_PlacementIndex: equ $FFFFA271 ; source records reuse native respawn byte47
CB_FrameSynced: equ $FFFFA272 ; original-format actor proxies shared this update
CB_CollisionRemaining: equ $FFFFA274 ; boss-only last executed callback D7, FFFF full scan
 include "_inc/Sonic 2 Springs.asm"
 include "_inc/Chaotix Bosses.asm"
 include "_inc/Chaotix Kai.asm"
 include "_inc/Chaotix Selector.asm"
 include "_inc/Chaotix Kai Source.asm"
 include "32x/boss-queue68k.asm"
 include "32x/generated/boss-frame-maps.asm"
 include "32x/generated/boss-mesh-sources.asm"
 include "32x/generated/boss-source-palettes.asm"
 include "_inc/Chaotix Boss Entry.asm"
 include "_inc/Chaotix Boss Music.asm"
 include "_inc/Chaotix Boss Arena Runtime.asm"
 include "_inc/Chaotix Boss BBZ Bridge.asm"
CB_BankPointers:
 dc.l $02000000+CB_Bank_bbz,$02000000+CB_Bank_ssz
 dc.l $02000000+CB_Bank_aa,$02000000+CB_Bank_cttz
 dc.l $02000000+CB_Bank_final,$02000000+CB_Bank_kai
CB_RequestFinalStage:
 jsr (BPN_SceneBarrier).l
 move.b #7,(v_egg_encounter).w
 move.w #id_WORLD*$100,(v_world_pending).w
 clr.b (v_world_active).w
 clr.b (v_lastlamp).w
 move.w #1,(f_restart).w
 rts
CB_ResumeGame:
 jmp (Pause_RequestWorld).l
; Standalone Kai begins after its retail introduction, retaining the actual
; multi-phase controller, multipart hitboxes, and rotating-square arena field.
CB_EndgameInit:
 cmpi.b #7,(v_egg_encounter).w
 bne.s @selector
 jmp (CB_KaiInit).l
@selector:
 jmp (CB_SelectorInit).l

        ; Ring floor solver resides in audited DAC-tail padding at $95800.

        include "_inc/Chaotix Boss MD Capture.asm"

        include "_inc/Chaotix Boss Raster Capture.asm"

        include "32x/boss-bbz-redraw-capture68k.asm"

        include "32x/boss-pipeline-native.asm"
        include "32x/boss-pipeline-ready.asm"

 include "32x/boss-collision-bound68k.asm"

 include "32x/boss-ssz-panel-actor68k.asm"
 include "32x/boss-ssz-md68k.asm"

; Credits occupy audited sound-bank padding at $96C00, outside resident boss code.
