 org $FFFFA300
 jsr ($883202).l
 move.w #2,($A15120).l
MeshWait: tst.w ($A15120).l
 bne.s MeshWait
 move.w #$B055,($FFFFA3F0).w
MeshDone: bra.s MeshDone
