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
	!org $60000
Music81:
	include "sound/s3k/music/Mus81 - GHZ.asm"
	shared Music81
Music82:
	include "sound/s3k/music/Mus82 - TTZ.asm"
	shared Music82
Music83:
	include "sound/s3k/music/Mus83 - BBZ.asm"
	shared Music83
Music84:
	include "sound/s3k/music/Mus84 - SSZ.asm"
	shared Music84
Music85:
	include "sound/s3k/music/Mus85 - AA.asm"
	shared Music85
Music86:
	include "sound/s3k/music/Mus86 - AA.asm"
	shared Music86
Music87:
	include "sound/s3k/music/Mus87 - Invincibility.asm"
	shared Music87
Music88:
	include "sound/s3k/music/Mus88 - Extra Life.asm"
	shared Music88
Music89:
	include "sound/s3k/music/Mus89 - MM.asm"
	shared Music89
Music8A:
	include "sound/s3k/music/Mus8A - Title Screen.asm"
	shared Music8A
Music8B:
        include "sound/s3k/music/Mus8B - CTTZ.asm"
	shared Music8B
Music8C:
	include "sound/s3k/music/Mus8C - Boss.asm"
	shared Music8C
Music8E:
	include "sound/s3k/music/Mus8E - Sonic Got Through.asm"
	shared Music8E
Music8F:
	include "sound/s3k/music/Mus8F - Game Over.asm"
	shared Music8F
Music90:
	include "sound/s3k/music/Mus90 - Continue Screen.asm"
	shared Music90
Music91 = Music81
	shared Music91
Music92:
	include "sound/s3k/music/Mus92 - Drowning.asm"
	shared Music92
Music93 = Music81
	shared Music93
; Append the Island score without relocating any existing music stream.
Music8D:
        include "sound/s3k/music/Mus8D - Island.asm"
        shared Music8D
MusicIslandEnd:
        shared MusicIslandEnd
; World themes append after existing music; Moonrise shares unused SFX padding.
Music94:
        include "sound/s3k/music/Mus94 - World.asm"
        shared Music94
MusicWorld94End:
        shared MusicWorld94End
Music95:
        include "sound/s3k/music/Mus95 - World.asm"
        shared Music95
MusicWorld95End:
        shared MusicWorld95End
Music96:
        include "sound/s3k/music/Mus96 - World.asm"
        shared Music96
MusicWorld96End:
        shared MusicWorld96End
Music99:
        include "sound/s3k/music/Mus99 - World.asm"
        shared Music99
MusicWorld99End:
        shared MusicWorld99End
	if * > $68000
	fatal "Music bank overflow"
	endif
	org $68000
SndBank:
	shared SndBank
SoundA0:
	include "sound/s3k/sfx/SndA0 - Jump.asm"
	shared SoundA0
SoundA1:
	include "sound/s3k/sfx/SndA1 - Lamppost.asm"
	shared SoundA1
SoundA2:
	include "sound/s3k/sfx/SndA2.asm"
	shared SoundA2
SoundA3:
	include "sound/s3k/sfx/SndA3 - Death.asm"
	shared SoundA3
SoundA4:
	include "sound/s3k/sfx/SndA4 - Skid.asm"
	shared SoundA4
SoundA5:
	include "sound/s3k/sfx/SndA5.asm"
	shared SoundA5
SoundA6:
	include "sound/s3k/sfx/SndA6 - Hit Spikes.asm"
	shared SoundA6
SoundA7:
	include "sound/s3k/sfx/SndA7 - Push Block.asm"
	shared SoundA7
SoundA8:
	include "sound/s3k/sfx/SndA8 - SS Goal.asm"
	shared SoundA8
SoundA9:
	include "sound/s3k/sfx/SndA9 - SS Item.asm"
	shared SoundA9
SoundAA:
	include "sound/s3k/sfx/SndAA - Splash.asm"
	shared SoundAA
SoundAB:
	include "sound/s3k/sfx/SndAB.asm"
	shared SoundAB
SoundAC:
	include "sound/s3k/sfx/SndAC - Hit Boss.asm"
	shared SoundAC
SoundAD:
	include "sound/s3k/sfx/SndAD - Get Bubble.asm"
	shared SoundAD
SoundAE:
	include "sound/s3k/sfx/SndAE - Fireball.asm"
	shared SoundAE
SoundAF:
	include "sound/s3k/sfx/SndAF - Shield.asm"
	shared SoundAF
SoundB0:
	include "sound/s3k/sfx/SndB0 - Saw.asm"
	shared SoundB0
SoundB1:
	include "sound/s3k/sfx/SndB1 - Electric.asm"
	shared SoundB1
SoundB2:
	include "sound/s3k/sfx/SndB2 - Drown Death.asm"
	shared SoundB2
SoundB3:
	include "sound/s3k/sfx/SndB3 - Flamethrower.asm"
	shared SoundB3
SoundB4:
	include "sound/s3k/sfx/SndB4 - Bumper.asm"
	shared SoundB4
SoundB5:
	include "sound/s3k/sfx/SndB5 - Ring.asm"
	shared SoundB5
SoundB6:
	include "sound/s3k/sfx/SndB6 - Spikes Move.asm"
	shared SoundB6
SoundB7:
	include "sound/s3k/sfx/SndB7 - Rumbling.asm"
	shared SoundB7
SoundB8:
	include "sound/s3k/sfx/SndB8.asm"
	shared SoundB8
SoundB9:
	include "sound/s3k/sfx/SndB9 - Collapse.asm"
	shared SoundB9
SoundBA:
	include "sound/s3k/sfx/SndBA - SS Glass.asm"
	shared SoundBA
SoundBB:
	include "sound/s3k/sfx/SndBB - Door.asm"
	shared SoundBB
SoundBC:
	include "sound/s3k/sfx/SndBC - Teleport.asm"
	shared SoundBC
SoundBD:
	include "sound/s3k/sfx/SndBD - ChainStomp.asm"
	shared SoundBD
SoundBE:
	include "sound/s3k/sfx/SndBE - Roll.asm"
	shared SoundBE
SoundBF:
	include "sound/s3k/sfx/SndBF - Get Continue.asm"
	shared SoundBF
SoundC0:
	include "sound/s3k/sfx/SndC0 - Basaran Flap.asm"
	shared SoundC0
SoundC1:
	include "sound/s3k/sfx/SndC1 - Break Item.asm"
	shared SoundC1
SoundC2:
	include "sound/s3k/sfx/SndC2 - Drown Warning.asm"
	shared SoundC2
SoundC3:
	include "sound/s3k/sfx/SndC3 - Giant Ring.asm"
	shared SoundC3
SoundC4:
	include "sound/s3k/sfx/SndC4 - Bomb.asm"
	shared SoundC4
SoundC5:
	include "sound/s3k/sfx/SndC5 - Cash Register.asm"
	shared SoundC5
SoundC6:
	include "sound/s3k/sfx/SndC6 - Ring Loss.asm"
	shared SoundC6
SoundC7:
	include "sound/s3k/sfx/SndC7 - Chain Rising.asm"
	shared SoundC7
SoundC8:
	include "sound/s3k/sfx/SndC8 - Burning.asm"
	shared SoundC8
SoundC9:
	include "sound/s3k/sfx/SndC9 - Hidden Bonus.asm"
	shared SoundC9
SoundCA:
	include "sound/s3k/sfx/SndCA - Enter SS.asm"
	shared SoundCA
SoundCB:
	include "sound/s3k/sfx/SndCB - Wall Smash.asm"
	shared SoundCB
SoundCC:
	include "sound/s3k/sfx/SndCC - Spring.asm"
	shared SoundCC
SoundCD:
	include "sound/s3k/sfx/SndCD - Switch.asm"
	shared SoundCD
SoundCE:
	include "sound/s3k/sfx/SndCE - Ring Left Speaker.asm"
	shared SoundCE
SoundCF:
	include "sound/s3k/sfx/SndCF - Signpost.asm"
	shared SoundCF
SoundD0:
	include "sound/s3k/sfx/SndD0 - Waterfall.asm"
	shared SoundD0
SoundD1:
	include "sound/s3k/sfx/SndD1 - Spindash Rev.asm"
	shared SoundD1
SoundD2:
	include "sound/s3k/sfx/SndD2 - Spindash Release.asm"
	shared SoundD2
        if * > $68C00
        fatal "SFX overlaps reserved transition art"
        endif
        org $6F200
Music97:
        include "sound/s3k/music/Mus97 - World.asm"
        shared Music97
MusicWorld97End:
        shared MusicWorld97End
Music98:
        include "sound/s3k/music/Mus98 - World.asm"
        shared Music98
MusicWorld98End:
        shared MusicWorld98End
        if * > $70000
        fatal "Moonrise overlaps DAC bank"
        endif
        org $70000
DAC_Offsets:
	shared DAC_Offsets
	dc.w little_endian(DACEntry1-$70000+$8000)
	dc.w little_endian(DACEntry2-$70000+$8000)
	dc.w little_endian(DACEntry3-$70000+$8000)
	dc.w little_endian(DACEntry4-$70000+$8000)
	dc.w little_endian(DACEntry5-$70000+$8000)
	dc.w little_endian(DACEntry6-$70000+$8000)
	dc.w little_endian(DACEntry7-$70000+$8000)
	dc.w little_endian(DACEntry8-$70000+$8000)
	dc.w little_endian(DACEntry9-$70000+$8000)
	dc.w little_endian(DACEntry10-$70000+$8000)
	dc.w little_endian(DACEntry11-$70000+$8000)
	dc.w little_endian(DACEntry12-$70000+$8000)
	dc.w little_endian(DACEntry13-$70000+$8000)
	dc.w little_endian(DACEntry14-$70000+$8000)
	dc.w little_endian(DACEntry15-$70000+$8000)
	dc.w little_endian(DACEntry16-$70000+$8000)
	dc.w little_endian(DACEntry17-$70000+$8000)
	dc.w little_endian(DACEntry18-$70000+$8000)
	dc.w little_endian(DACEntry19-$70000+$8000)
	dc.w little_endian(DACEntry20-$70000+$8000)
	dc.w little_endian(DACEntry21-$70000+$8000)
	dc.w little_endian(DACEntry22-$70000+$8000)
	dc.w little_endian(DACEntry23-$70000+$8000)
	dc.w little_endian(DACEntry24-$70000+$8000)
	dc.w little_endian(DACEntry25-$70000+$8000)
	dc.w little_endian(DACEntry26-$70000+$8000)
	dc.w little_endian(DACEntry27-$70000+$8000)
	dc.w little_endian(DACEntry28-$70000+$8000)
	dc.w little_endian(DACEntry29-$70000+$8000)
	dc.w little_endian(DACEntry30-$70000+$8000)
	dc.w little_endian(DACEntry31-$70000+$8000)
	dc.w little_endian(DACEntry32-$70000+$8000)
	dc.w little_endian(DACEntry33-$70000+$8000)
	dc.w little_endian(DACEntry34-$70000+$8000)
	dc.w little_endian(DACEntry35-$70000+$8000)
	dc.w little_endian(DACEntry36-$70000+$8000)
	dc.w little_endian(DACEntry37-$70000+$8000)
	dc.w little_endian(DACEntry38-$70000+$8000)
	dc.w little_endian(DACEntry39-$70000+$8000)
	dc.w little_endian(DACEntry40-$70000+$8000)
	dc.w little_endian(DACEntry41-$70000+$8000)
	dc.w little_endian(DACEntry42-$70000+$8000)
	dc.w little_endian(DACEntry43-$70000+$8000)
	dc.w little_endian(DACEntry44-$70000+$8000)
	dc.w little_endian(DACEntry45-$70000+$8000)
	dc.w little_endian(DACEntry46-$70000+$8000)
	dc.w little_endian(DACEntry47-$70000+$8000)
	dc.w little_endian(DACEntry48-$70000+$8000)
	dc.w little_endian(DACEntry49-$70000+$8000)
	dc.w little_endian(DACEntry50-$70000+$8000)
	dc.w little_endian(DACEntry51-$70000+$8000)
	dc.w little_endian(DACEntry52-$70000+$8000)
	dc.w little_endian(DACEntry53-$70000+$8000)
	dc.w little_endian(DACEntry54-$70000+$8000)
	dc.w little_endian(DACEntry55-$70000+$8000)
	dc.w little_endian(DACEntry56-$70000+$8000)
	dc.w little_endian(DACEntry57-$70000+$8000)
	dc.w little_endian(DACEntry58-$70000+$8000)
	dc.w little_endian(DACEntry59-$70000+$8000)
	dc.w little_endian(DACEntry60-$70000+$8000)
	dc.w little_endian(DACEntry61-$70000+$8000)
	dc.w little_endian(DACEntry62-$70000+$8000)
	dc.w little_endian(DACEntry63-$70000+$8000)
	dc.w little_endian(DACEntry64-$70000+$8000)
	dc.w little_endian(DACEntry65-$70000+$8000)
	dc.w little_endian(DACEntry66-$70000+$8000)
	dc.w little_endian(DACEntry67-$70000+$8000)
	dc.w little_endian(DACEntry68-$70000+$8000)
	dc.w little_endian(DACEntry69-$70000+$8000)
	dc.w little_endian(DACEntry70-$70000+$8000)
	dc.w little_endian(DACEntry71-$70000+$8000)
	dc.w little_endian(DACEntry72-$70000+$8000)
	dc.w little_endian(DACEntry73-$70000+$8000)
	dc.w little_endian(DACEntry74-$70000+$8000)
	dc.w little_endian(DACEntry75-$70000+$8000)
	dc.w little_endian(DACEntry76-$70000+$8000)
	dc.w little_endian(DACEntry77-$70000+$8000)
	dc.w little_endian(DACEntry78-$70000+$8000)
	dc.w little_endian(DACEntry79-$70000+$8000)
	dc.w little_endian(DACEntry80-$70000+$8000)
	dc.w little_endian(DACEntry81-$70000+$8000)
	dc.w little_endian(DACEntry82-$70000+$8000)
	dc.w little_endian(DACEntry83-$70000+$8000)
	dc.w little_endian(DACEntry84-$70000+$8000)
	dc.w little_endian(DACEntry85-$70000+$8000)
	dc.w little_endian(DACEntry86-$70000+$8000)
	dc.w little_endian(DACEntry87-$70000+$8000)
	dc.w little_endian(DACEntry88-$70000+$8000)
	dc.w little_endian(DACEntry89-$70000+$8000)
	dc.w little_endian(DACEntry90-$70000+$8000)
	dc.w little_endian(DACEntry91-$70000+$8000)
	dc.w little_endian(DACEntry92-$70000+$8000)
	dc.w little_endian(DACEntry93-$70000+$8000)
	dc.w little_endian(DACEntry94-$70000+$8000)
	dc.w little_endian(DACEntry95-$70000+$8000)
	dc.w little_endian(DACEntry96-$70000+$8000)
	dc.w little_endian(DACEntry97-$70000+$8000)
	dc.w little_endian(DACEntry98-$70000+$8000)
	dc.w little_endian(DACEntry99-$70000+$8000)
	dc.w little_endian(DACEntry100-$70000+$8000)
	dc.w little_endian(DACEntry101-$70000+$8000)
	dc.w little_endian(DACEntry102-$70000+$8000)
	dc.w little_endian(DACEntry103-$70000+$8000)
	dc.w little_endian(DACEntry104-$70000+$8000)
	dc.w little_endian(DACEntry105-$70000+$8000)
	dc.w little_endian(DACEntry106-$70000+$8000)
	dc.w little_endian(DACEntry107-$70000+$8000)
	dc.w little_endian(DACEntry108-$70000+$8000)
	dc.w little_endian(DACEntry109-$70000+$8000)
	dc.w little_endian(DACEntry110-$70000+$8000)
	dc.w little_endian(DACEntry111-$70000+$8000)
	dc.w little_endian(DACEntry112-$70000+$8000)
	dc.w little_endian(DACEntry113-$70000+$8000)
	dc.w little_endian(DACEntry114-$70000+$8000)
	dc.w little_endian(DACEntry115-$70000+$8000)
	dc.w little_endian(DACEntry116-$70000+$8000)
	dc.w little_endian(DACEntry117-$70000+$8000)
	dc.w little_endian(DACEntry118-$70000+$8000)
	dc.w little_endian(DACEntry119-$70000+$8000)
	dc.w little_endian(DACEntry120-$70000+$8000)
	dc.w little_endian(DACEntry121-$70000+$8000)
	dc.w little_endian(DACEntry122-$70000+$8000)
	dc.w little_endian(DACEntry123-$70000+$8000)
	dc.w little_endian(DACEntry124-$70000+$8000)
	dc.w little_endian(DACEntry125-$70000+$8000)
	dc.w little_endian(DACEntry126-$70000+$8000)
	dc.w little_endian(DACEntry127-$70000+$8000)
	dc.w little_endian(DACEntry128-$70000+$8000)
DACEntry1:
	dc.b 22
	dc.w little_endian(S1KickEnd-S1Kick),little_endian(S1Kick-$70000+$8000)
DACEntry2:
	dc.b 1
	dc.w little_endian(S1SnareEnd-S1Snare),little_endian(S1Snare-$70000+$8000)
DACEntry3:
	dc.b 26
	dc.w little_endian(S1TimpaniEnd-S1Timpani),little_endian(S1Timpani-$70000+$8000)
DACEntry4:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry5:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry6:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry7:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry8:
	dc.b 17
	dc.w little_endian(S1TimpaniEnd-S1Timpani),little_endian(S1Timpani-$70000+$8000)
DACEntry9:
	dc.b 20
	dc.w little_endian(S1TimpaniEnd-S1Timpani),little_endian(S1Timpani-$70000+$8000)
DACEntry10:
	dc.b 27
	dc.w little_endian(S1TimpaniEnd-S1Timpani),little_endian(S1Timpani-$70000+$8000)
DACEntry11:
	dc.b 28
	dc.w little_endian(S1TimpaniEnd-S1Timpani),little_endian(S1Timpani-$70000+$8000)
DACEntry12:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry13:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry14:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry15:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry16:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry17:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry18:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry19:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry20:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry21:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry22:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry23:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry24:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry25:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry26:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry27:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry28:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry29:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry30:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry31:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry32:
	dc.b 23
	dc.w little_endian(S2Sample1End-S2Sample1),little_endian(S2Sample1-$70000+$8000)
DACEntry33:
	dc.b 1
	dc.w little_endian(S2Sample2End-S2Sample2),little_endian(S2Sample2-$70000+$8000)
DACEntry34:
	dc.b 6
	dc.w little_endian(S2Sample3End-S2Sample3),little_endian(S2Sample3-$70000+$8000)
DACEntry35:
	dc.b 8
	dc.w little_endian(S2Sample4End-S2Sample4),little_endian(S2Sample4-$70000+$8000)
DACEntry36:
	dc.b 27
	dc.w little_endian(S2Sample5End-S2Sample5),little_endian(S2Sample5-$70000+$8000)
DACEntry37:
	dc.b 10
	dc.w little_endian(S2Sample6End-S2Sample6),little_endian(S2Sample6-$70000+$8000)
DACEntry38:
	dc.b 27
	dc.w little_endian(S2Sample7End-S2Sample7),little_endian(S2Sample7-$70000+$8000)
DACEntry39:
	dc.b 18
	dc.w little_endian(S2Sample5End-S2Sample5),little_endian(S2Sample5-$70000+$8000)
DACEntry40:
	dc.b 21
	dc.w little_endian(S2Sample5End-S2Sample5),little_endian(S2Sample5-$70000+$8000)
DACEntry41:
	dc.b 28
	dc.w little_endian(S2Sample5End-S2Sample5),little_endian(S2Sample5-$70000+$8000)
DACEntry42:
	dc.b 29
	dc.w little_endian(S2Sample5End-S2Sample5),little_endian(S2Sample5-$70000+$8000)
DACEntry43:
	dc.b 2
	dc.w little_endian(S2Sample6End-S2Sample6),little_endian(S2Sample6-$70000+$8000)
DACEntry44:
	dc.b 5
	dc.w little_endian(S2Sample6End-S2Sample6),little_endian(S2Sample6-$70000+$8000)
DACEntry45:
	dc.b 8
	dc.w little_endian(S2Sample6End-S2Sample6),little_endian(S2Sample6-$70000+$8000)
DACEntry46:
	dc.b 8
	dc.w little_endian(S2Sample7End-S2Sample7),little_endian(S2Sample7-$70000+$8000)
DACEntry47:
	dc.b 11
	dc.w little_endian(S2Sample7End-S2Sample7),little_endian(S2Sample7-$70000+$8000)
DACEntry48:
	dc.b 18
	dc.w little_endian(S2Sample7End-S2Sample7),little_endian(S2Sample7-$70000+$8000)
DACEntry49:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry50:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry51:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry52:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry53:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry54:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry55:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry56:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry57:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry58:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry59:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry60:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry61:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry62:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry63:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry64:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry65:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry66:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry67:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry68:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry69:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry70:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry71:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry72:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry73:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry74:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry75:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry76:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry77:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry78:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry79:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry80:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry81:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry82:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry83:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry84:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry85:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry86:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry87:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry88:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry89:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry90:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry91:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry92:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry93:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry94:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry95:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry96:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry97:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry98:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry99:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry100:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry101:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry102:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry103:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry104:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry105:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry106:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry107:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry108:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry109:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry110:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry111:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry112:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry113:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry114:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry115:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry116:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry117:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry118:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry119:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry120:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry121:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry122:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry123:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry124:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry125:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry126:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry127:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
DACEntry128:
	dc.b 1
	dc.w little_endian(SilentSampleEnd-SilentSample),little_endian(SilentSample-$70000+$8000)
S1Kick:	binclude "sound/s3k/dac/S1 kick.dpcm"
S1KickEnd:
S1Snare:	binclude "sound/s3k/dac/S1 snare.dpcm"
S1SnareEnd:
S1Timpani:	binclude "sound/s3k/dac/S1 timpani.dpcm"
S1TimpaniEnd:
S2Sample1:	binclude "sound/s3k/dac/S2 Sample 1.dpcm"
S2Sample1End:
S2Sample2:	binclude "sound/s3k/dac/S2 Sample 2.dpcm"
S2Sample2End:
S2Sample3:	binclude "sound/s3k/dac/S2 Sample 3.dpcm"
S2Sample3End:
S2Sample4:	binclude "sound/s3k/dac/S2 Sample 4.dpcm"
S2Sample4End:
S2Sample5:	binclude "sound/s3k/dac/S2 Sample 5.dpcm"
S2Sample5End:
S2Sample6:	binclude "sound/s3k/dac/S2 Sample 6.dpcm"
S2Sample6End:
S2Sample7:	binclude "sound/s3k/dac/S2 Sample 7.dpcm"
S2Sample7End:
SilentSample:
	dc.b 0
SilentSampleEnd:
        shared SilentSampleEnd
	if * > $78000
	fatal "DAC bank overflow"
	endif
        if * > $75800
        fatal "DAC samples exceed the fixed sound slot"
        endif
        org $76000
Music9A:
        include "sound/s3k/music/Mus9A - Egg.asm"
        shared Music9A
MusicEggEnd:
        shared MusicEggEnd
Music9B:
        include "sound/s3k/music/Mus9B - Combi.asm"
        shared Music9B
MusicCombiEnd:
        shared MusicCombiEnd
Music9C:
        include "sound/s3k/music/Mus9C - Egg.asm"
        shared Music9C
MusicSodaPopEnd:
        shared MusicSodaPopEnd
        if * > $78000
        fatal "Egg Barrier music overlaps SEGA PCM"
        endif
	org $78000
SEGA_PCM:
	binclude "sound/dac/sega.pcm"
SEGA_PCM_End:
	shared SEGA_PCM,SEGA_PCM_End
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
MusicD7:
 include "sound/s3k/music/MusD7 - Super Sonic.asm"
 shared MusicD7
MusicD7End:
 shared MusicD7End
BossMusicEnd:
	shared BossMusicEnd
	if (BossMusicStart&$7FFF)<>0
	fatal "Boss music bank must start on a Z80 32KB boundary"
	endif
	if BossMusicEnd>BossMusicStart+$8000
	fatal "Boss music exceeds one Z80 bank"
	endif
