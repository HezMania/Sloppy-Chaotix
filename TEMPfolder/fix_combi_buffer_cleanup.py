from pathlib import Path
p=Path('32x/player-bank-live.asm');s=p.read_text();needle='PlayerBankFinishRefresh:\n';assert needle in s;s=s.replace(needle,'''PlayerBankFinishRefresh:
        mov.l #PlayerPalettePending,r1
        mov.l @r1,r0
        tst r0,r0
        bt PlayerBankFinishOrdinary
        ; Live actor changes must retire both old bitmap generations. Retain
        ; the visible bank until the ordinary PrepareBuffer path clears and
        ; redraws its hidden replacement, then repeat for the other bank.
        mov.l #Banks,r1
        mov #-1,r0
        mov.l r0,@r1
        add #64,r1
        mov.l r0,@r1
        mov.l #HudBanks,r1
        mov.l r0,@r1
        add #64,r1
        mov.l r0,@r1
        ; Object decode views can refer into shared transition scratch/cache
        ; ranges. Purge those views without reloading the resident World bank.
        mov.l #$20000000+SlaveArtBank,r1
        mov.l r0,@r1
        mov #0,r0
        mov.l #$20000000+SSZCachedCount,r1
        mov.l r0,@r1
        mov.l #$20000000+SSZCachedEnd,r1
        mov.l r0,@r1
        mov.l #$20000000+MirroredObjectSource,r1
        mov.l r0,@r1
        mov.l r0,@(8,r1)
PlayerBankFinishOrdinary:
''',1);p.write_text(s)
