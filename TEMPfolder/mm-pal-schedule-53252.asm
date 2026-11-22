 org $7F800
JoyHook:
 cmpi.b #5,($FFFFFE10).w
 bne.s joyOriginal
 cmpi.b #12,($FFFFF600).w
 bne.s joyOriginal
 addq.l #1,($FF7400).l
joyOriginal:
 dc.b $41,$F8,$F6,$04,$43,$F9,$00,$A1,$00,$03
 jmp ($10FE2).l
 org $7F900
MusicHook:
 cmpi.b #5,($FFFFFE10).w
 bne.s musicOriginal
 cmpi.b #12,($FFFFF600).w
 bne.s musicOriginal
 addq.l #1,($FF7404).l
musicOriginal:jmp ($111A6).l
