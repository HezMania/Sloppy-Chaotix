 org $7F000
 addq.w #1,($FFFFFFBE).w
 moveq #1,d7
 cmpi.w #8,($FFFFFFBE).w
 blo.s done
 moveq #0,d7
done:
 rts
