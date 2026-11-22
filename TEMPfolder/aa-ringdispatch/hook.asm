 org $1916E
 cmpi.b #2,5(a0)
 beq.w $1924A
 jmp ($7F000).l
 org $7F000
 moveq #0,d0
 move.b 5(a0),d0
 lea ($1917C).l,a1
 move.w Table(pc,d0.w),d1
 jmp (a1,d1.w)
Table: incbin "TEMPfolder/aa-ringdispatch/index.bin"
