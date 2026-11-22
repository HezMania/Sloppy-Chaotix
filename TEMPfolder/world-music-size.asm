	cpu 68000
	include "sound/s3k/as-macros.asm"
SonicDriverVer = 3
FixMusicAndSFXDataBugs = 1
little_endian function x,((x&$FF)<<8)|((x>>8)&$FF)
z80_ptr function x,little_endian($8000|(x&$7FFF))
	include "sound/s3k/smps-macros.asm"
fTone_01 = $28
fTone_02 = $29
fTone_03 = $2A
fTone_04 = $2B
fTone_05 = $2C
fTone_06 = $2D
fTone_07 = $2E
fTone_08 = $2F
fTone_09 = $30
	include "sound/s3k/samples.asm"

 !org $A0000
WorldSize94:
 include "sound/s3k/music/Mus94 - World.asm"
 shared WorldSize94
WorldSize95:
 include "sound/s3k/music/Mus95 - World.asm"
 shared WorldSize95
WorldSize96:
 include "sound/s3k/music/Mus96 - World.asm"
 shared WorldSize96
WorldSize97:
 include "sound/s3k/music/Mus97 - World.asm"
 shared WorldSize97
WorldSizeEnd:
 shared WorldSizeEnd
