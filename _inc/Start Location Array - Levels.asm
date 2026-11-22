; ---------------------------------------------------------------------------
; Sonic start location array
; ---------------------------------------------------------------------------

		incbin "startpos/ttz.bin"
		incbin "startpos/ttz.bin"
		incbin "startpos/ttz.bin"
		incbin "startpos/ttz.bin"
		incbin	"startpos\ghz1.bin"
		incbin	"startpos\ghz2.bin"
		incbin	"startpos\ghz3.bin"
		dc.w	$80,$A8

        incbin "startpos/bbz1.bin"
        incbin "startpos/bbz2.bin"
        incbin "startpos/bbz3.bin"
        incbin "startpos/bbz4.bin"
        rept 4
        dc.w $B8,$800
        endr
        rept 4
        dc.w $B8,$800
        endr
        rept 4
        dc.w $F8,$C50
        endr
		        rept 4
        dc.w $B8,$800
        endr
        rept 4
        dc.w $B8,$800
        endr
        rept 4
        dc.w 184,112
        endr
        zonewarning StartLocArray,$10
        incbin "startpos/bbz5.bin"
		even
