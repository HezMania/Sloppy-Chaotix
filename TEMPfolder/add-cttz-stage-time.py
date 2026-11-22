from pathlib import Path
p=Path('32x/boot.asm');s=p.read_text();needle='''        swap d2
        cmpi.b #id_MM,(v_zone).w
        bne.s @checkAATime''';new='''        swap d2
        cmpi.b #id_CTTZ,(v_zone).w
        bne.s @checkMMTime
        swap d2
        move.w (v_cttz_time).w,d0
        lsl.w #8,d0
        lsl.w #3,d0
        or.w d0,d2
        swap d2
        bra.w @stageReady
@checkMMTime:
        cmpi.b #id_MM,(v_zone).w
        bne.s @checkAATime''';assert s.count(needle)==1;s=s.replace(needle,new);p.write_bytes(s.encode('ascii'))
