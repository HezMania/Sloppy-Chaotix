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
	include "sound/s3k/boss-placement.asm"
	!org BossMusicROM
BossMusicStart:
	shared BossMusicStart
Music9D:
	include "sound/s3k/music/Mus9D - Boss.asm"
	shared Music9D
Music9DEnd:
	shared Music9DEnd
Music9E:
	include "sound/s3k/music/Mus9E - Boss.asm"
	shared Music9E
Music9EEnd:
	shared Music9EEnd
Music9F:
	include "sound/s3k/music/Mus9F - Boss.asm"
	shared Music9F
Music9FEnd:
	shared Music9FEnd
MusicD4:
	include "sound/s3k/music/MusD4 - Boss.asm"
	shared MusicD4
MusicD4End:
	shared MusicD4End
MusicD5:
	include "sound/s3k/music/MusD5 - Boss.asm"
	shared MusicD5
MusicD5End:
	shared MusicD5End
MusicD6:
	include "sound/s3k/music/MusD6 - Boss.asm"
	shared MusicD6
MusicD6End:
	shared MusicD6End
BossMusicEnd:
	shared BossMusicEnd
	if (BossMusicStart&$7FFF)<>0
	fatal "Boss music bank must start on a Z80 32KB boundary"
	endif
	if BossMusicEnd>BossMusicStart+$8000
	fatal "Boss music exceeds one Z80 bank"
	endif
