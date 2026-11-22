Mars_MarkPair equ $16F2
 include "Constants.asm"
 include "Variables.asm"
CBMD_Error equ $FFFF7D18
BP_MD_Replay equ $3AFDBC
CB_BankPointers equ $3AFA50
Mars_ObjectExchange equ $1406
Mars_MarkShieldPair equ $165A
WaitForVBla equ $1246A
GameModeArray equ 0
ptr_GM_Level equ $C
 org $100000
 include "32x/boss-pipeline-native.asm"
