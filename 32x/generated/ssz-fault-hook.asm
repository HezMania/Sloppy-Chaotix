 org $1FF000
 movem.l d0-a7,($FFFFA200).w
 move.l sp,a0
 lea ($FFFFA240).w,a1
 moveq #31,d0
copy: move.w (a0)+,(a1)+
 dbf d0,copy
loop: bra.s loop
