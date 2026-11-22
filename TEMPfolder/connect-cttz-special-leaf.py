from pathlib import Path
p=Path('32x/cttz-queue68k.asm');s=p.read_text();needle='''        move.w #$8400,d2
        move.b obFrame(a0),d2
        bne.s @modelReady
        btst #3,obGfx+1(a0)
        bne.s @modelReady
        andi.w #$FBFF,d2
@modelReady:''';new='''        moveq #0,d2
        move.b obFrame(a0),d2
        cmpi.w #CTTZ_Frame_08C_0,d2
        blo.s @ordinaryModel
        cmpi.w #CTTZ_Frame_0D8_0,d2
        bhi.s @ordinaryModel
        bsr.w Mars_CTTZSpecialModel
        bra.s @modelReady
@ordinaryModel:
        ori.w #$8400,d2
        tst.b d2
        bne.s @modelReady
        btst #3,obGfx+1(a0)
        bne.s @modelReady
        andi.w #$FBFF,d2
@modelReady:''';assert needle in s;s=s.replace(needle,new);p.write_bytes(s.encode('ascii'))
