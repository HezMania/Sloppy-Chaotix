; ---------------------------------------------------------------------------
; Animation script - monitors
; ---------------------------------------------------------------------------
Ani_Monitor:	dc.w @static-Ani_Monitor, @eggman-Ani_Monitor, @sonic-Ani_Monitor
		dc.w @shoes-Ani_Monitor, @shield-Ani_Monitor, @invincible-Ani_Monitor
		dc.w @rings-Ani_Monitor, @s-Ani_Monitor, @goggles-Ani_Monitor
		dc.w @breaking-Ani_Monitor
        dc.w @combine-Ani_Monitor,@partner-Ani_Monitor,@grow-Ani_Monitor,@swap-Ani_Monitor
        dc.w @shrink-Ani_Monitor
@static:	dc.b 1,	0, 1, 2, afEnd
		even
@eggman:	dc.b 1,	0, 3, 3, 1, 3, 3, 2, 3,	3, afEnd
		even
@sonic:		dc.b 1,	0, 4, 4, 1, 4, 4, 2, 4,	4, afEnd
		even
@shoes:		dc.b 1,	0, 5, 5, 1, 5, 5, 2, 5,	5, afEnd
		even
@shield:	dc.b 1,	0, 6, 6, 1, 6, 6, 2, 6,	6, afEnd
		even
@invincible:	dc.b 1,	0, 7, 7, 1, 7, 7, 2, 7,	7, afEnd
		even
@rings:		dc.b 1,	0, 8, 8, 1, 8, 8, 2, 8,	8, afEnd
		even
@s:		dc.b 1,	0, 9, 9, 1, 9, 9, 2, 9,	9, afEnd
		even
@goggles:	dc.b 1,	0, $A, $A, 1, $A, $A, 2, $A, $A, afEnd
		even
@breaking:	dc.b 2,	0, 1, 2, $B, afBack, 1
		even
@combine: dc.b 1,0,12,12,1,12,12,2,12,12,afEnd
        even
@partner: dc.b 1,0,13,13,1,13,13,2,13,13,afEnd
        even
@grow: dc.b 1,0,14,14,1,14,14,2,14,14,afEnd
        even
@swap: dc.b 1,0,15,15,1,15,15,2,15,15,afEnd
        even

@shrink: dc.b 1,0,16,16,1,16,16,2,16,16,afEnd
        even
