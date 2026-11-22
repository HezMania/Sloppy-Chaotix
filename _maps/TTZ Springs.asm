Map_TTZSprings:
	dc.w frame0-Map_TTZSprings
	dc.w frame1-Map_TTZSprings
	dc.w frame2-Map_TTZSprings
	dc.w frame3-Map_TTZSprings
	dc.w frame4-Map_TTZSprings
	dc.w frame5-Map_TTZSprings
	dc.w frame6-Map_TTZSprings
	dc.w frame7-Map_TTZSprings
frame0: dc.b 2
	dc.b $F0,$03,$98,$2D,$F8
	dc.b $F8,$01,$98,$0E,$00
frame1: dc.b 2
	dc.b $F0,$03,$80,$2D,$00
	dc.b $F8,$01,$80,$0E,$F8
frame2: dc.b 2
	dc.b $00,$0C,$90,$29,$F8
	dc.b $F8,$04,$90,$00,$00
frame3: dc.b 2
	dc.b $F0,$0C,$88,$29,$F8
	dc.b $F8,$04,$88,$00,$00
frame4: dc.b 2
	dc.b $EC,$0F,$98,$31,$F4
	dc.b $EC,$0A,$98,$10,$FC
frame5: dc.b 2
	dc.b $EC,$0F,$90,$31,$EC
	dc.b $EC,$0A,$90,$10,$EC
frame6: dc.b 2
	dc.b $EC,$0F,$88,$31,$F4
	dc.b $F4,$0A,$88,$10,$FC
frame7: dc.b 2
	dc.b $EC,$0F,$80,$31,$EC
	dc.b $F4,$0A,$80,$10,$EC
	even
