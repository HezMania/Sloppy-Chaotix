; ---------------------------------------------------------------------------
; Object pointers
; ---------------------------------------------------------------------------
ptr_SonicPlayer:	dc.l SonicPlayer	; $01
ptr_Obj02:		dc.l BBZSpring ; legacy ID alias; new placements use $04
ptr_Obj03:		dc.l TTZSpikes
ptr_Obj04:		dc.l BBZSpring
ptr_Obj05:		dc.l BBZGate
ptr_Obj06:		dc.l BBZPlatform
ptr_Obj07:		dc.l BBZSwitch
ptr_BBZSpikeBall:		dc.l BBZSpikeBall		; $08
ptr_BBZFlower:	dc.l BBZFlower
ptr_BBZPunchBot:		dc.l BBZPunchBot
ptr_BBZPunchFist:		dc.l BBZPunchFist
ptr_BBZLeaf:		dc.l BBZLeaf
ptr_Signpost:		dc.l Signpost
ptr_TitleSonic:		dc.l BBZRingGroup
ptr_PSBTM:		dc.l BBZRingGroup16
ptr_Obj10:		dc.l Obj10		; $10
ptr_Bridge:		dc.l Bridge
ptr_SpinningLight:	dc.l BBZZ_WallSwitch
ptr_LavaMaker:		dc.l BBZZ_FloorSwitch
ptr_LavaBall:		dc.l BBZZ_LinkDoor
ptr_SwingingPlatform:	dc.l SwingingPlatform
ptr_Harpoon:		dc.l BBZZ_PincerEnemy
ptr_Helix:		dc.l Helix
ptr_BasicPlatform:	dc.l BasicPlatform	; $18
ptr_Obj19:		dc.l Obj19
ptr_CollapseLedge:	dc.l CollapseLedge
ptr_WaterSurface:	dc.l BBZZ_RingDoor
ptr_Scenery:		dc.l Scenery
ptr_MagicSwitch:	dc.l NullObject
ptr_BallHog:		dc.l BBZZ_Spider
ptr_Crabmeat:		dc.l Crabmeat
ptr_Cannonball:		dc.l BBZZ_Bumper		; $20
ptr_HUD:		dc.l HUD
ptr_BuzzBomber:		dc.l BuzzBomber
ptr_Missile:		dc.l Missile
ptr_MissileDissolve:	dc.l MissileDissolve
ptr_Rings:		dc.l Rings
ptr_Monitor:		dc.l Monitor
ptr_ExplosionItem:	dc.l ExplosionItem
ptr_Animals:		dc.l Animals		; $28
ptr_Points:		dc.l Points
ptr_AutoDoor:		dc.l BBZZ_TransportLift
ptr_Chopper:		dc.l Chopper
ptr_Jaws:		dc.l BBZZ_StageControl
ptr_Burrobot:		dc.l BBZZ_Marker
ptr_PowerUp:		dc.l PowerUp
ptr_LargeGrass:		dc.l BBZZ_ZoneExit
ptr_GlassBlock:		dc.l BBZZ_Bee		; $30
ptr_ChainStomp:		dc.l BBZZ_RemoteDoor
ptr_Button:		dc.l NullObject
ptr_PushBlock:		dc.l NullObject
ptr_TitleCard:		dc.l TitleCard
ptr_GrassFire:		dc.l NullObject
ptr_Spikes:		dc.l Spikes
ptr_RingLoss:		dc.l RingLoss
ptr_ShieldItem:		dc.l ShieldItem		; $38
ptr_GameOverCard:	dc.l GameOverCard
ptr_GotThroughCard:	dc.l GotThroughCard
ptr_PurpleRock:		dc.l PurpleRock
ptr_SmashWall:		dc.l SmashWall
ptr_BossGreenHill:	dc.l BossGreenHill
ptr_Prison:		dc.l Prison
ptr_ExplosionBomb:	dc.l ExplosionBomb
ptr_MotoBug:		dc.l MotoBug		; $40
ptr_Springs:		dc.l BBZSpring ; legacy $41 alias; new placements use $04
ptr_Newtron:		dc.l Newtron
ptr_Roller:		dc.l SSZ_Obj008
ptr_EdgeWalls:		dc.l EdgeWalls
ptr_SideStomp:		dc.l SSZ_Obj0C8
ptr_MarbleBrick:	dc.l SSZ_Obj140
ptr_Bumper:		dc.l SSZ_Obj144
ptr_BossBall:		dc.l BossBall		; $48
ptr_WaterSound:		dc.l WaterSound
ptr_VanishSonic:	dc.l SSZ_Obj158
ptr_GiantRing:		dc.l SSZ_Obj178
ptr_GeyserMaker:	dc.l SSZ_Obj1E4
ptr_LavaGeyser:		dc.l SSZ_Obj258
ptr_LavaWall:		dc.l SSZ_Obj264
ptr_Obj4F:		dc.l SSZ_Obj268
ptr_Yadrin:		dc.l SSZ_Obj26C		; $50
ptr_SmashBlock:		dc.l SSZ_Obj2C0
ptr_MovingBlock:	dc.l SSZ_Obj2C8
ptr_CollapseFloor:	dc.l SSZ_Obj2D8
ptr_LavaTag:		dc.l SSZ_Obj2DC
ptr_Basaran:		dc.l AA_Obj004
ptr_FloatingBlock:	dc.l AA_Obj00C
ptr_SpikeBall:		dc.l AA_Obj01C
ptr_BigSpikeBall:	dc.l AA_Obj034	; $58
ptr_Elevator:		dc.l AA_Obj044
ptr_CirclingPlatform:	dc.l AA_Obj050
ptr_Staircase:		dc.l AA_Obj174
ptr_Pylon:		dc.l AA_Obj280
ptr_Fan:		dc.l AA_Obj284
ptr_Seesaw:		dc.l AA_Obj28C
ptr_Bomb:		dc.l AA_Obj290
ptr_Orbinaut:		dc.l AA_Obj2F0		; $60
ptr_LabyrinthBlock:	dc.l AA_Obj2F4
ptr_Gargoyle:		dc.l AA_Obj008
ptr_LabyrinthConvey:	dc.l AA_Obj140
ptr_Bubble:		dc.l AA_Obj178
ptr_Waterfall:		dc.l MM_Obj0E0
ptr_Junction:		dc.l MM_Obj140
ptr_RunningDisc:	dc.l MM_Obj15C
ptr_Conveyor:		dc.l MM_Obj1B0		; $68
ptr_SpinPlatform:	dc.l MM_Obj1BC
ptr_Saws:		dc.l MM_Obj1DC
ptr_ScrapStomp:		dc.l MM_Obj220
ptr_VanishPlatform:	dc.l MM_Obj234
ptr_Flamethrower:	dc.l MM_Obj254
ptr_Electro:		dc.l MM_Obj278
ptr_SpinConvey:		dc.l MM_Obj27C
ptr_Girder:		dc.l NullObject		; $70
ptr_Invisibarrier:	dc.l Invisibarrier
ptr_Teleport:		dc.l NullObject
ptr_BossMarble:		dc.l NullObject
ptr_BossFire:		dc.l NullObject
ptr_BossSpringYard:	dc.l NullObject
ptr_BossBlock:		dc.l NullObject
ptr_BossLabyrinth:	dc.l NullObject
ptr_Caterkiller:	dc.l NullObject	; $78
ptr_Lamppost:		dc.l Lamppost
ptr_BossStarLight:	dc.l GiantReward
ptr_BossSpikeball:	dc.l EggBarrier ; encounter-only former boss slot
ptr_RingFlash:		dc.l NullObject
ptr_HiddenBonus:	dc.l HiddenBonus
ptr_SSResult:		dc.l NullObject
ptr_SSRChaos:		dc.l NullObject
ptr_ContScrItem:	dc.l ContScrItem	; $80
ptr_ContSonic:		dc.l ContSonic
ptr_ScrapEggman:	dc.l NullObject
ptr_FalseFloor:		dc.l NullObject
ptr_EggmanCylinder:	dc.l NullObject
ptr_BossFinal:		dc.l NullObject
ptr_BossPlasma:		dc.l NullObject
ptr_EndSonic:		dc.l NullObject
ptr_EndChaos:		dc.l NullObject		; $88
ptr_EndSTH:		dc.l NullObject
ptr_CreditsText:	dc.l NullObject
ptr_EndEggman:		dc.l NullObject
ptr_TryChaos:		dc.l NullObject

NullObject:
		jmp	(DeleteObject).l	; removed IDs safely release their native slot

id_SonicPlayer:		equ ((ptr_SonicPlayer-Obj_Index)/4)+1		; $01
id_Obj02:		equ ((ptr_Obj02-Obj_Index)/4)+1
id_Obj03:		equ ((ptr_Obj03-Obj_Index)/4)+1
id_Obj04:		equ ((ptr_Obj04-Obj_Index)/4)+1
id_Obj05:		equ ((ptr_Obj05-Obj_Index)/4)+1
id_Obj06:		equ ((ptr_Obj06-Obj_Index)/4)+1
id_Obj07:		equ ((ptr_Obj07-Obj_Index)/4)+1
id_BBZSpikeBall:		equ ((ptr_BBZSpikeBall-Obj_Index)/4)+1		; $08
id_BBZFlower:	equ ((ptr_BBZFlower-Obj_Index)/4)+1
id_BBZPunchBot:		equ ((ptr_BBZPunchBot-Obj_Index)/4)+1
id_BBZPunchFist:		equ ((ptr_BBZPunchFist-Obj_Index)/4)+1
id_BBZLeaf:		equ ((ptr_BBZLeaf-Obj_Index)/4)+1
id_Signpost:		equ ((ptr_Signpost-Obj_Index)/4)+1
id_TitleSonic:		equ ((ptr_TitleSonic-Obj_Index)/4)+1
id_PSBTM:		equ ((ptr_PSBTM-Obj_Index)/4)+1
id_Obj10:		equ ((ptr_Obj10-Obj_Index)/4)+1			; $10
id_Bridge:		equ ((ptr_Bridge-Obj_Index)/4)+1
id_SpinningLight:	equ ((ptr_SpinningLight-Obj_Index)/4)+1
id_LavaMaker:		equ ((ptr_LavaMaker-Obj_Index)/4)+1
id_LavaBall:		equ ((ptr_LavaBall-Obj_Index)/4)+1
id_SwingingPlatform:	equ ((ptr_SwingingPlatform-Obj_Index)/4)+1
id_Harpoon:		equ ((ptr_Harpoon-Obj_Index)/4)+1
id_Helix:		equ ((ptr_Helix-Obj_Index)/4)+1
id_BasicPlatform:	equ ((ptr_BasicPlatform-Obj_Index)/4)+1		; $18
id_Obj19:		equ ((ptr_Obj19-Obj_Index)/4)+1
id_CollapseLedge:	equ ((ptr_CollapseLedge-Obj_Index)/4)+1
id_WaterSurface:	equ ((ptr_WaterSurface-Obj_Index)/4)+1
id_Scenery:		equ ((ptr_Scenery-Obj_Index)/4)+1
id_MagicSwitch:		equ ((ptr_MagicSwitch-Obj_Index)/4)+1
id_BallHog:		equ ((ptr_BallHog-Obj_Index)/4)+1
id_Crabmeat:		equ ((ptr_Crabmeat-Obj_Index)/4)+1
id_Cannonball:		equ ((ptr_Cannonball-Obj_Index)/4)+1		; $20
id_HUD:			equ ((ptr_HUD-Obj_Index)/4)+1
id_BuzzBomber:		equ ((ptr_BuzzBomber-Obj_Index)/4)+1
id_Missile:		equ ((ptr_Missile-Obj_Index)/4)+1
id_MissileDissolve:	equ ((ptr_MissileDissolve-Obj_Index)/4)+1
id_Rings:		equ ((ptr_Rings-Obj_Index)/4)+1
id_Monitor:		equ ((ptr_Monitor-Obj_Index)/4)+1
id_ExplosionItem:	equ ((ptr_ExplosionItem-Obj_Index)/4)+1
id_Animals:		equ ((ptr_Animals-Obj_Index)/4)+1		; $28
id_Points:		equ ((ptr_Points-Obj_Index)/4)+1
id_AutoDoor:		equ ((ptr_AutoDoor-Obj_Index)/4)+1
id_Chopper:		equ ((ptr_Chopper-Obj_Index)/4)+1
id_Jaws:		equ ((ptr_Jaws-Obj_Index)/4)+1
id_Burrobot:		equ ((ptr_Burrobot-Obj_Index)/4)+1
id_PowerUp:		equ ((ptr_PowerUp-Obj_Index)/4)+1
id_LargeGrass:		equ ((ptr_LargeGrass-Obj_Index)/4)+1
id_GlassBlock:		equ ((ptr_GlassBlock-Obj_Index)/4)+1		; $30
id_ChainStomp:		equ ((ptr_ChainStomp-Obj_Index)/4)+1
id_Button:		equ ((ptr_Button-Obj_Index)/4)+1
id_PushBlock:		equ ((ptr_PushBlock-Obj_Index)/4)+1
id_TitleCard:		equ ((ptr_TitleCard-Obj_Index)/4)+1
id_GrassFire:		equ ((ptr_GrassFire-Obj_Index)/4)+1
id_Spikes:		equ ((ptr_Spikes-Obj_Index)/4)+1
id_RingLoss:		equ ((ptr_RingLoss-Obj_Index)/4)+1
id_ShieldItem:		equ ((ptr_ShieldItem-Obj_Index)/4)+1		; $38
id_GameOverCard:	equ ((ptr_GameOverCard-Obj_Index)/4)+1
id_GotThroughCard:	equ ((ptr_GotThroughCard-Obj_Index)/4)+1
id_PurpleRock:		equ ((ptr_PurpleRock-Obj_Index)/4)+1
id_SmashWall:		equ ((ptr_SmashWall-Obj_Index)/4)+1
id_BossGreenHill:	equ ((ptr_BossGreenHill-Obj_Index)/4)+1
id_Prison:		equ ((ptr_Prison-Obj_Index)/4)+1
id_ExplosionBomb:	equ ((ptr_ExplosionBomb-Obj_Index)/4)+1
id_MotoBug:		equ ((ptr_MotoBug-Obj_Index)/4)+1		; $40
id_Springs:		equ id_Obj04 ; canonical spring placement
id_Newtron:		equ ((ptr_Newtron-Obj_Index)/4)+1
id_Roller:		equ ((ptr_Roller-Obj_Index)/4)+1
id_EdgeWalls:		equ ((ptr_EdgeWalls-Obj_Index)/4)+1
id_SideStomp:		equ ((ptr_SideStomp-Obj_Index)/4)+1
id_MarbleBrick:		equ ((ptr_MarbleBrick-Obj_Index)/4)+1
id_Bumper:		equ ((ptr_Bumper-Obj_Index)/4)+1
id_BossBall:		equ ((ptr_BossBall-Obj_Index)/4)+1		; $48
id_WaterSound:		equ ((ptr_WaterSound-Obj_Index)/4)+1
id_VanishSonic:		equ ((ptr_VanishSonic-Obj_Index)/4)+1
id_GiantRing:		equ ((ptr_GiantRing-Obj_Index)/4)+1
id_GeyserMaker:		equ ((ptr_GeyserMaker-Obj_Index)/4)+1
id_LavaGeyser:		equ ((ptr_LavaGeyser-Obj_Index)/4)+1
id_LavaWall:		equ ((ptr_LavaWall-Obj_Index)/4)+1
id_Obj4F:		equ ((ptr_Obj4F-Obj_Index)/4)+1
id_Yadrin:		equ ((ptr_Yadrin-Obj_Index)/4)+1		; $50
id_SmashBlock:		equ ((ptr_SmashBlock-Obj_Index)/4)+1
id_MovingBlock:		equ ((ptr_MovingBlock-Obj_Index)/4)+1
id_CollapseFloor:	equ ((ptr_CollapseFloor-Obj_Index)/4)+1
id_LavaTag:		equ ((ptr_LavaTag-Obj_Index)/4)+1
id_Basaran:		equ ((ptr_Basaran-Obj_Index)/4)+1
id_FloatingBlock:	equ ((ptr_FloatingBlock-Obj_Index)/4)+1
id_SpikeBall:		equ ((ptr_SpikeBall-Obj_Index)/4)+1
id_BigSpikeBall:	equ ((ptr_BigSpikeBall-Obj_Index)/4)+1		; $58
id_Elevator:		equ ((ptr_Elevator-Obj_Index)/4)+1
id_CirclingPlatform:	equ ((ptr_CirclingPlatform-Obj_Index)/4)+1
id_Staircase:		equ ((ptr_Staircase-Obj_Index)/4)+1
id_Pylon:		equ ((ptr_Pylon-Obj_Index)/4)+1
id_Fan:			equ ((ptr_Fan-Obj_Index)/4)+1
id_Seesaw:		equ ((ptr_Seesaw-Obj_Index)/4)+1
id_Bomb:		equ ((ptr_Bomb-Obj_Index)/4)+1
id_Orbinaut:		equ ((ptr_Orbinaut-Obj_Index)/4)+1		; $60
id_LabyrinthBlock:	equ ((ptr_LabyrinthBlock-Obj_Index)/4)+1
id_Gargoyle:		equ ((ptr_Gargoyle-Obj_Index)/4)+1
id_LabyrinthConvey:	equ ((ptr_LabyrinthConvey-Obj_Index)/4)+1
id_Bubble:		equ ((ptr_Bubble-Obj_Index)/4)+1
id_Waterfall:		equ ((ptr_Waterfall-Obj_Index)/4)+1
id_Junction:		equ ((ptr_Junction-Obj_Index)/4)+1
id_RunningDisc:		equ ((ptr_RunningDisc-Obj_Index)/4)+1
id_Conveyor:		equ ((ptr_Conveyor-Obj_Index)/4)+1		; $68
id_SpinPlatform:	equ ((ptr_SpinPlatform-Obj_Index)/4)+1
id_Saws:		equ ((ptr_Saws-Obj_Index)/4)+1
id_ScrapStomp:		equ ((ptr_ScrapStomp-Obj_Index)/4)+1
id_VanishPlatform:	equ ((ptr_VanishPlatform-Obj_Index)/4)+1
id_Flamethrower:	equ ((ptr_Flamethrower-Obj_Index)/4)+1
id_Electro:		equ ((ptr_Electro-Obj_Index)/4)+1
id_SpinConvey:		equ ((ptr_SpinConvey-Obj_Index)/4)+1
id_Girder:		equ ((ptr_Girder-Obj_Index)/4)+1		; $70
id_Invisibarrier:	equ ((ptr_Invisibarrier-Obj_Index)/4)+1
id_Teleport:		equ ((ptr_Teleport-Obj_Index)/4)+1
id_BossMarble:		equ ((ptr_BossMarble-Obj_Index)/4)+1
id_BossFire:		equ ((ptr_BossFire-Obj_Index)/4)+1
id_BossSpringYard:	equ ((ptr_BossSpringYard-Obj_Index)/4)+1
id_BossBlock:		equ ((ptr_BossBlock-Obj_Index)/4)+1
id_BossLabyrinth:	equ ((ptr_BossLabyrinth-Obj_Index)/4)+1
id_Caterkiller:		equ ((ptr_Caterkiller-Obj_Index)/4)+1		; $78
id_Lamppost:		equ ((ptr_Lamppost-Obj_Index)/4)+1
id_BossStarLight:	equ ((ptr_BossStarLight-Obj_Index)/4)+1
id_BossSpikeball:	equ ((ptr_BossSpikeball-Obj_Index)/4)+1
id_RingFlash:		equ ((ptr_RingFlash-Obj_Index)/4)+1
id_HiddenBonus:		equ ((ptr_HiddenBonus-Obj_Index)/4)+1
id_SSResult:		equ ((ptr_SSResult-Obj_Index)/4)+1
id_SSRChaos:		equ ((ptr_SSRChaos-Obj_Index)/4)+1
id_ContScrItem:		equ ((ptr_ContScrItem-Obj_Index)/4)+1		; $80
id_ContSonic:		equ ((ptr_ContSonic-Obj_Index)/4)+1
id_ScrapEggman:		equ ((ptr_ScrapEggman-Obj_Index)/4)+1
id_FalseFloor:		equ ((ptr_FalseFloor-Obj_Index)/4)+1
id_EggmanCylinder:	equ ((ptr_EggmanCylinder-Obj_Index)/4)+1
id_BossFinal:		equ ((ptr_BossFinal-Obj_Index)/4)+1
id_BossPlasma:		equ ((ptr_BossPlasma-Obj_Index)/4)+1
id_EndSonic:		equ ((ptr_EndSonic-Obj_Index)/4)+1
id_EndChaos:		equ ((ptr_EndChaos-Obj_Index)/4)+1		; $88
id_EndSTH:		equ ((ptr_EndSTH-Obj_Index)/4)+1
id_CreditsText:		equ ((ptr_CreditsText-Obj_Index)/4)+1
id_EndEggman:		equ ((ptr_EndEggman-Obj_Index)/4)+1
id_TryChaos:		equ ((ptr_TryChaos-Obj_Index)/4)+1

id_GiantReward: equ ((ptr_BossStarLight-Obj_Index)/4)+1 ; shared slot $7A

id_EggBarrier: equ id_BossSpikeball
