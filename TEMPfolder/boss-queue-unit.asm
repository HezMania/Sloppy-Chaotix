 org 0
CB_CTTZSplitExtraCounter: equ 2
CB_SSZSplitExtraCounter: equ 6
CB_QueueKaiField: equ $1000
v_egg_encounter: equ $FFFFFF8D
v_mars_objectcount: equ $FFFFF590
v_mars_objectposes: equ $FFFFC800
v_screenposx: equ $FFFFF700
v_screenposy: equ $FFFFF704
EB_Record: equ $154DE8
EB_Dirty: equ $154E10
CB_GeometryIDs: equ $FFFF9C80
CB_PalettePending: equ $FFFF9CA0
CB_ResourceMode: equ $FFFF9CB4
CB_GeometryScratch: equ $FFFF9E00
CB_PaletteRAM: equ $FFFF9D00
CB_PaletteHigh: equ $FFFF9CC0
CB_unk_9D3696: equ $20000
CB_off_9D37E4: equ $21000
CB_word_9D3C9E: equ $22000
 include "32x/boss-queue68k.asm"
 include "32x/generated/boss-frame-maps.asm"
 include "32x/generated/boss-mesh-sources.asm"
 include "32x/generated/boss-source-palettes.asm"




