 include "Constants.asm"
 include "Variables.asm"
 include "Macros.asm"
v_world_time equ $FFFFFFE8
v_world_scrollstate equ $FFFF9F20
v_world_scenery equ $FFFFFFA0
v_world_atlas_ready equ $FFFFFF9F
bgm_World equ $94
World_InitObjects equ $100
NemDec equ $100
KosDec equ $100
BBZ_UploadArt equ $100
MM_UploadStagedStrip equ $100
lhead: macro plc1,lvlgfx,plc2,sixteen,twofivesix,music,pal
 dc.l (plc1<<24)+lvlgfx
 dc.l (plc2<<24)+sixteen
 dc.l twofivesix
 dc.b 0,music,pal,pal
 endm
 org $1000
 include "_inc/World Archive.asm"
 include "_inc/World Scenery Archive.asm"
 include "_inc/World Config.asm"
palid_BBZ equ 0
