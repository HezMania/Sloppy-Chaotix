 org $7F000
 btst #2,($FFFFFFA6).w
 beq.s normal
 cmpi.b #1,($FFFFFFA7).w
 beq.s normal
 subq.b #1,($FFFFFFA7).w
 rts
normal:
 jsr ($2660A).l
 jsr ($26628).l
 jmp ($267E2).l
