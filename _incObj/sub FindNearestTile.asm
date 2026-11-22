 ; Return a native 128x128 chunk block pointer for the existing physics sensors.
FindNearestTile:
		jsr (LevelChunkAt128).l
		lsl.w #7,d1
		move.w d2,d0
		andi.w #$70,d0
		add.w d0,d1
		move.w d3,d0
		lsr.w #3,d0
		andi.w #$E,d0
		add.w d0,d1
		lea (v_128x128).l,a1
		adda.w d1,a1
		rts
