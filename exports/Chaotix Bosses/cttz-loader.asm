 org $FFFFA300
 move.w #$D45E,($FFFFD01E).w
 lea ($FFFFA380).w,a0
 jsr ($882EF8).l
 jsr ($883202).l
 move.w #2,($A15120).l
wait: tst.w ($A15120).l
 bne.s wait
 move.w #$B055,($FFFFA3F0).w
done: bra.s done
