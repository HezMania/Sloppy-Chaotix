Map_TTZSpikes:
	dc.w frame0-Map_TTZSpikes
	dc.w frame1-Map_TTZSpikes
	dc.w frame2-Map_TTZSpikes
frame0: dc.b 1
	dc.b $F0,$0F,$00,$00,$F0
frame1: dc.b 1
	dc.b $F0,$0F,$10,$00,$F0
frame2: dc.b 1
	dc.b $F4,$0F,$08,$28,$F4
	even
