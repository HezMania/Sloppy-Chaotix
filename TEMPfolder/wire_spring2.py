from pathlib import Path
root=Path.cwd()
for stem in ('SSZ','AA','MM','CTTZ','Island'):
 p=root/f'_inc/{stem} Objects.asm';s=p.read_text();start=s.index(f'{stem}Spring:');u=s.index('@update:',start);end=s.index('\n@done:',u);end=s.index('\n',s.index('rts',end))+1
 # Preserve original initialization/source type and exact map identity.
 if stem=='Island':tail='        jmp (CTTZ_Unload).l\n'
 else:tail=f'        out_of_range {stem}_Delete\n        rts\n'
 s=s[:u]+'@update:\n        jsr (Spring2_Update).l\n        jsr (DisplaySprite).l\n'+tail+s[end:];p.write_text(s)

p=root/'_incObj/41 Springs.asm';s=p.read_text();main=s[s.index('Spring_Main:'):s.index('Spring_Up:')]
# The subtype includes orientation in its high nibble; only bit1 selects power.
main=main.replace('andi.w\t#$F,d0','andi.w\t#2,d0')
p.write_text('''; Standard Sonic1 art with Sonic2 independent-player collision and launch.
spring_pow: equ $34
Spring_Powers: dc.w -$1000,-$A00
Springs:
 tst.b obRoutine(a0)
 bne.w @update
 jsr (Spring_Main).l
@update:
 tst.w $32(a0)
 beq.w @contact
 subq.w #1,$32(a0)
@contact:
 move.b #2,obRoutine(a0)
 btst #4,obSubtype(a0)
 bne.w @horizontal
 btst #5,obSubtype(a0)
 bne.w @down
 jsr (Spring_Up).l
 bra.w @frame
@down:
 move.b #$E,obRoutine(a0)
 jsr (Spring_Dwn).l
 bra.w @frame
@horizontal:
 move.b #8,obRoutine(a0)
 jsr (Spring_LR).l
@frame:
 clr.b obFrame(a0)
 tst.w $32(a0)
 beq.w @direction
 move.b #1,obFrame(a0)
 cmpi.w #4,$32(a0)
 bhi.w @direction
 move.b #2,obFrame(a0)
@direction:
 btst #4,obSubtype(a0)
 beq.w @draw
 addq.b #3,obFrame(a0)
@draw:
 jsr (DisplaySprite).l
 out_of_range DeleteObject
 rts
'''+main+'''
Spring_Up: jmp (Spring2_Up).l
Spring_LR: jmp (Spring2_Horizontal).l
Spring_Dwn: jmp (Spring2_Down).l
''')
