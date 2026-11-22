; ---------------------------------------------------------------------------
; Level Headers
; ---------------------------------------------------------------------------

LevelHeaders:

lhead:	macro plc1,lvlgfx,plc2,sixteen,twofivesix,music,pal
	dc.l (plc1<<24)+lvlgfx
	dc.l (plc2<<24)+sixteen
	dc.l twofivesix
	dc.b 0, music, pal, pal
	endm

; 1st PLC, level gfx (unused), 2nd PLC, 16x16 data, 128x128 data,
; music (unused), palette (unused), palette

;		1st PLC				2nd PLC				128x128 data			palette
;				level gfx*			16x16 data			music*

	lhead plcid_TTZ,Nem_TTZ_FG,plcid_TTZ2,Blk16_TTZ,Blk128_TTZ,bgm_TTZ,palid_TTZ
	lhead	plcid_GHZ,	Nem_GHZ_2nd,	plcid_GHZ2,	Blk16_GHZ,	Blk128_GHZ,	bgm_GHZ,	palid_GHZ	; Green Hill
	lhead plcid_BBZ,Nem_BBZ,plcid_BBZ2,Blk16_BBZ,Blk128_BBZ,bgm_BBZ,palid_BBZ
        lhead 0,Nem_BBZ,0,Blk16_BBZ,Blk128_BBZ,bgm_BBZ,palid_BBZ
        lhead 0,Nem_BBZ,0,Blk16_BBZ,Blk128_BBZ,bgm_AAOff,palid_BBZ
        lhead 0,Nem_BBZ,0,0,Blk128_BBZ,bgm_MM,palid_BBZ
	        lhead 0,Nem_BBZ,0,0,Blk128_BBZ,bgm_CTTZ,palid_BBZ
        lhead 0,Nem_BBZ,0,0,Blk128_BBZ,bgm_ISL,palid_BBZ
        lhead 0,Nem_BBZ,0,0,Blk128_BBZ,bgm_World,palid_BBZ
        zonewarning LevelHeaders,$10
	even

;	* music and level gfx are actually set elsewhere, so these values are useless
