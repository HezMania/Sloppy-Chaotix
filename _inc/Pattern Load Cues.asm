; ---------------------------------------------------------------------------
; Pattern load cues
; ---------------------------------------------------------------------------
ArtLoadCues:

ptr_PLC_Main:		dc.w PLC_Main-ArtLoadCues
ptr_PLC_Main2:		dc.w PLC_Main2-ArtLoadCues
ptr_PLC_Explode:	dc.w PLC_Explode-ArtLoadCues
ptr_PLC_GameOver:	dc.w PLC_GameOver-ArtLoadCues
PLC_Levels:
ptr_PLC_TTZ: dc.w PLC_TTZ-ArtLoadCues
ptr_PLC_TTZ2: dc.w PLC_TTZ2-ArtLoadCues
ptr_PLC_GHZ:		dc.w PLC_GHZ-ArtLoadCues
ptr_PLC_GHZ2:		dc.w PLC_GHZ2-ArtLoadCues
ptr_PLC_BBZ: dc.w PLC_BBZ-ArtLoadCues
ptr_PLC_BBZ2: dc.w PLC_BBZ2-ArtLoadCues
        dc.w PLC_BBZ2-ArtLoadCues,PLC_BBZ2-ArtLoadCues
        dc.w PLC_BBZ2-ArtLoadCues,PLC_BBZ2-ArtLoadCues
        dc.w PLC_BBZ2-ArtLoadCues,PLC_BBZ2-ArtLoadCues
			        dc.w PLC_BBZ2-ArtLoadCues,PLC_BBZ2-ArtLoadCues
        dc.w PLC_BBZ2-ArtLoadCues,PLC_BBZ2-ArtLoadCues
        dc.w PLC_BBZ2-ArtLoadCues,PLC_BBZ2-ArtLoadCues
        zonewarning PLC_Levels,4
ptr_PLC_TitleCard:	dc.w PLC_TitleCard-ArtLoadCues
ptr_PLC_Boss:		dc.w PLC_Boss-ArtLoadCues
ptr_PLC_Signpost:	dc.w PLC_Signpost-ArtLoadCues
PLC_Animals:
ptr_PLC_TTZAnimals: dc.w PLC_GHZAnimals-ArtLoadCues
ptr_PLC_GHZAnimals:	dc.w PLC_GHZAnimals-ArtLoadCues
ptr_PLC_BBZAnimals: dc.w PLC_GHZAnimals-ArtLoadCues
        dc.w PLC_GHZAnimals-ArtLoadCues
        dc.w PLC_GHZAnimals-ArtLoadCues
        dc.w PLC_GHZAnimals-ArtLoadCues
			dc.w PLC_GHZAnimals-ArtLoadCues
        dc.w PLC_GHZAnimals-ArtLoadCues
        dc.w PLC_GHZAnimals-ArtLoadCues
        zonewarning PLC_Animals,2
ptr_PLC_EndCard: dc.w PLC_EndCard-ArtLoadCues


ptr_PLC_BBZAct2: dc.w PLC_BBZAct2-ArtLoadCues
ptr_PLC_BBZAct3: dc.w PLC_BBZAct3-ArtLoadCues
ptr_PLC_BBZAct4: dc.w PLC_BBZAct4-ArtLoadCues
ptr_PLC_BBZAct5: dc.w PLC_BBZAct5-ArtLoadCues

ptr_PLC_SSZMain2: dc.w PLC_SSZMain2-ArtLoadCues
ptr_PLC_SSZExplode: dc.w PLC_SSZExplode-ArtLoadCues
ptr_PLC_SSZGameOver: dc.w PLC_SSZGameOver-ArtLoadCues
ptr_PLC_SSZSignpost: dc.w PLC_SSZSignpost-ArtLoadCues

plcm:	macro gfx,vram
	dc.l gfx
	dc.w vram
	endm

; ---------------------------------------------------------------------------
; Pattern load cues - standard block 1
; ---------------------------------------------------------------------------
PLC_Main:	dc.w ((PLC_Mainend-PLC_Main-2)/6)-1
		plcm	Nem_Lamp, $F400		; lamppost
        if Hybrid32X=0
		plcm	Nem_Hud, $D940		; HUD
		plcm	Nem_Lives, $FA80	; lives	counter
		plcm	Nem_Ring, $F640 	; rings
        endc ; 32X HUD, lives and rings are resident bitmap assets
		plcm	Nem_Points, $F2E0	; points from enemy
	PLC_Mainend:
; ---------------------------------------------------------------------------
; Pattern load cues - standard block 2
; ---------------------------------------------------------------------------
PLC_Main2:	dc.w ((PLC_Main2end-PLC_Main2-2)/6)-1
		plcm	Nem_Monitors, $D000	; monitors
		plcm	Nem_Shield, $A820	; shield
		plcm	Nem_Stars, $AB80	; invincibility	stars
	PLC_Main2end:
; ---------------------------------------------------------------------------
; Pattern load cues - explosion
; ---------------------------------------------------------------------------
PLC_Explode:	dc.w ((PLC_Explodeend-PLC_Explode-2)/6)-1
		plcm	Nem_Explode, $B400	; explosion
	PLC_Explodeend:
; ---------------------------------------------------------------------------
; Pattern load cues - game/time	over
; ---------------------------------------------------------------------------
PLC_GameOver:	dc.w ((PLC_GameOverend-PLC_GameOver-2)/6)-1
		plcm	Nem_GameOver, $ABC0	; game/time over
	PLC_GameOverend:
; ---------------------------------------------------------------------------
; Pattern load cues - Green Hill
; ---------------------------------------------------------------------------
PLC_GHZ:	dc.w ((PLC_GHZ2-PLC_GHZ-2)/6)-1
		plcm	Nem_GHZ_1st, 0		; GHZ main patterns
		plcm	Nem_GHZ_2nd, $39A0	; GHZ secondary	patterns
		plcm	Nem_Stalk, $6B00	; flower stalk
		plcm	Nem_PplRock, $7A00	; purple rock
		plcm	Nem_Crabmeat, $8000	; crabmeat enemy
		plcm	Nem_Buzz, $8880		; buzz bomber enemy
		plcm	Nem_Chopper, $8F60	; chopper enemy
		plcm	Nem_Newtron, $9360	; newtron enemy
		plcm	Nem_Motobug, $9E00	; motobug enemy
		plcm	Nem_Spikes, $A360	; spikes
		plcm	Nem_HSpring, $A460	; horizontal spring
		plcm	Nem_VSpring, $A660	; vertical spring

PLC_GHZ2:	dc.w ((PLC_GHZ2end-PLC_GHZ2-2)/6)-1
		plcm	Nem_Swing, $7000	; swinging platform
		plcm	Nem_Bridge, $71C0	; bridge
		plcm	Nem_SpikePole, $7300	; spiked pole
		plcm	Nem_Ball, $7540		; giant	ball
		plcm	Nem_GhzWall1, $A1E0	; breakable wall
		plcm	Nem_GhzWall2, $6980	; normal wall
	PLC_GHZ2end:
; ---------------------------------------------------------------------------
; Pattern load cues - Labyrinth
; ---------------------------------------------------------------------------
PLC_TitleCard:	dc.w ((PLC_TitleCardend-PLC_TitleCard-2)/6)-1
		plcm	Nem_TitleCard, $B000
	PLC_TitleCardend:
; ---------------------------------------------------------------------------
; Pattern load cues - act 3 boss
; ---------------------------------------------------------------------------
PLC_Boss:	dc.w ((PLC_Bossend-PLC_Boss-2)/6)-1
		plcm	Nem_Eggman, $8000	; Eggman main patterns
		plcm	Nem_Weapons, $8D80	; Eggman's weapons
		plcm	Nem_Prison, $93A0	; prison capsule
		plcm	Nem_Exhaust, $A540	; exhaust flame
	PLC_Bossend:
; ---------------------------------------------------------------------------
; Pattern load cues - act 1/2 signpost
; ---------------------------------------------------------------------------
PLC_Signpost:	dc.w ((PLC_Signpostend-PLC_Signpost-2)/6)-1
		plcm	Nem_SignPost, $D000	; signpost
		plcm	Nem_Bonus, $96C0	; hidden bonus points
	PLC_Signpostend:
; ---------------------------------------------------------------------------
; Pattern load cues - beta special stage warp effect
; ---------------------------------------------------------------------------
PLC_GHZAnimals:	dc.w ((PLC_GHZAnimalsend-PLC_GHZAnimals-2)/6)-1
		plcm	Nem_Rabbit, $B000	; rabbit
		plcm	Nem_Flicky, $B240	; flicky
	PLC_GHZAnimalsend:
; ---------------------------------------------------------------------------
; Pattern load cues - LZ animals
; ---------------------------------------------------------------------------
; Pattern load cue IDs
; ---------------------------------------------------------------------------
plcid_Main:		equ (ptr_PLC_Main-ArtLoadCues)/2	; 0
plcid_Main2:		equ (ptr_PLC_Main2-ArtLoadCues)/2	; 1
plcid_Explode:		equ (ptr_PLC_Explode-ArtLoadCues)/2	; 2
plcid_GameOver:		equ (ptr_PLC_GameOver-ArtLoadCues)/2	; 3
plcid_GHZ:		equ (ptr_PLC_GHZ-ArtLoadCues)/2		; 4
plcid_GHZ2:		equ (ptr_PLC_GHZ2-ArtLoadCues)/2	; 5
plcid_TitleCard:	equ (ptr_PLC_TitleCard-ArtLoadCues)/2	; $10
plcid_Boss:		equ (ptr_PLC_Boss-ArtLoadCues)/2	; $11
plcid_Signpost:		equ (ptr_PLC_Signpost-ArtLoadCues)/2	; $12
plcid_GHZAnimals:	equ (ptr_PLC_GHZAnimals-ArtLoadCues)/2	; $15

PLC_TTZ: dc.w 4
        plcm Nem_TTZ_FG,0
        plcm Nem_TTZ_BG,$25E0
        plcm Nem_TTZ_Spring,$7000
        plcm Nem_TTZ_SpikesV,$7C00
        plcm Nem_TTZ_SpikesH,$7E00
PLC_TTZ2: dc.w -1
plcid_TTZ: equ (ptr_PLC_TTZ-ArtLoadCues)/2
plcid_TTZ2: equ (ptr_PLC_TTZ2-ArtLoadCues)/2

plcid_Animals: equ (PLC_Animals-ArtLoadCues)/2

; Results reuse enemy art space, preserving the partner graphics at B800-BFFF.
PLC_EndCard: dc.w 0
        plcm Nem_TitleCard,$8000
plcid_EndCard: equ (ptr_PLC_EndCard-ArtLoadCues)/2

PLC_BBZ:
        if Hybrid32X
        dc.w 2
        else
        dc.w 5
        plcm Nem_BBZObjects0,$9880
        plcm Nem_BBZObjects1,$B800
        plcm Nem_BBZObjects2,$D800
        endc
        plcm Nem_Spikes,$A360
        plcm Nem_HSpring,$A460
        plcm Nem_VSpring,$A660
PLC_BBZ2: dc.w -1
plcid_BBZ: equ (ptr_PLC_BBZ-ArtLoadCues)/2
plcid_BBZ2: equ (ptr_PLC_BBZ2-ArtLoadCues)/2

PLC_BBZAct2:
        if Hybrid32X
        dc.w 2
        else
        dc.w 5
        plcm Nem_BBZObjects0,$9880
        plcm Nem_BBZObjects1,$B800
        plcm Nem_BBZObjects2,$D800
        endc
        plcm Nem_Spikes,$A360
        plcm Nem_HSpring,$A460
        plcm Nem_VSpring,$A660
plcid_BBZAct2: equ (ptr_PLC_BBZAct2-ArtLoadCues)/2

PLC_BBZAct3:
        if Hybrid32X
        dc.w 2
        else
        dc.w 5
        plcm Nem_BBZObjects0,$9880
        plcm Nem_BBZObjects1,$B800
        plcm Nem_BBZObjects2,$D800
        endc
        plcm Nem_Spikes,$A360
        plcm Nem_HSpring,$A460
        plcm Nem_VSpring,$A660
plcid_BBZAct3: equ (ptr_PLC_BBZAct3-ArtLoadCues)/2

PLC_BBZAct4:
        if Hybrid32X
        dc.w 2
        else
        dc.w 5
        plcm Nem_BBZObjects0,$9880
        plcm Nem_BBZObjects1,$B800
        plcm Nem_BBZObjects2,$D800
        endc
        plcm Nem_Spikes,$A360
        plcm Nem_HSpring,$A460
        plcm Nem_VSpring,$A660
plcid_BBZAct4: equ (ptr_PLC_BBZAct4-ArtLoadCues)/2

PLC_BBZAct5:
        if Hybrid32X
        dc.w 2
        else
        dc.w 5
        plcm Nem_BBZObjects0,$9880
        plcm Nem_BBZObjects1,$B800
        plcm Nem_BBZObjects2,$D800
        endc
        plcm Nem_Spikes,$A360
        plcm Nem_HSpring,$A460
        plcm Nem_VSpring,$A660
plcid_BBZAct5: equ (ptr_PLC_BBZAct5-ArtLoadCues)/2

; SSZ terrain owns0..$AFFF. Native power-up patterns occupy $B800..$BFFF
; after the title card has left; native game-over reuses that dead-player area.
plcid_SSZMain2: equ (ptr_PLC_SSZMain2-ArtLoadCues)/2
plcid_SSZExplode: equ (ptr_PLC_SSZExplode-ArtLoadCues)/2
plcid_SSZGameOver: equ (ptr_PLC_SSZGameOver-ArtLoadCues)/2
plcid_SSZSignpost: equ (ptr_PLC_SSZSignpost-ArtLoadCues)/2
PLC_SSZMain2: dc.w 0
        plcm Nem_Monitors,$D000
PLC_SSZExplode: dc.w 2
        plcm Nem_Explode,$B400
        plcm Nem_Shield,$B800
        plcm Nem_Stars,$BB80
PLC_SSZGameOver: dc.w 0
        plcm Nem_GameOver,$B800
PLC_SSZSignpost: dc.w 0
        plcm Nem_SignPost,$D000
