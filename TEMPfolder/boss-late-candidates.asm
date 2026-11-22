 org $95200
 cmpi.b #2,($FFFFFF8D).w
 bhs.s boss
 jmp ($24C3C).l
boss:
 cmpi.w #$4250,($FFFFF5AA).w
 bne.s early
 cmpi.w #2,($FFFF7B82).l
 bne.s early
 rts
early:
 jmp ($24D64).l
 org $95300
 jsr ($3B0E18).l
 cmpi.b #2,($FFFFFF8D).w
 blo.s done
 cmpi.w #$4250,($FFFFF5AA).w
 bne.s done
 cmpi.w #2,($FFFF7B82).l
 bne.s done
 jmp ($24D64).l
done:rts
