 org $7F000
 lea ($C00004).l,a5
 cmpi.b #4,($FFFFFE10).w
 bne.s upload
 cmpi.b #12,($FFFFF600).w
 bne.s upload
 btst #2,($FFFFFFA6).w
 beq.s upload
 cmpi.b #8,($FFFFFFA7).w
 beq.s upload
 jmp ($10B5A).l
upload:
 incbin "TEMPfolder/aa-cram-idle/cram.bin"
 jmp ($10B5A).l
