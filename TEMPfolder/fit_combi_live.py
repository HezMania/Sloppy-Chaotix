from pathlib import Path
p=Path('32x/player-bank.asm');s=p.read_text();a=s.index('        ; Same-stage retries may retain the water compositor.');b=s.index('PlayerBankRefreshDone:',a);tail=s[a:b];s=s[:a]+'''        mov.l #PlayerBankFinishRefresh,r0
        jmp @r0
        nop
'''+s[b:];p.write_text(s)
p=Path('32x/player-bank-live.asm');s=p.read_text();at=s.index('        cnop 0,4\nPlayerBankLive:');s=s[:at]+'''PlayerBankFinishRefresh:
'''+tail+'''        rts
        nop
        lits
'''+s[at:];p.write_text(s)
p=Path('32x/sh2.asm');s=p.read_text();a=s.index('SwapBuffer:\n');b=s.index('        mov.l #$2000410A,r1',a);hook=s[a+len('SwapBuffer:\n'):b];s=s[:a]+'SwapBuffer:\n'+s[b:];s=s.replace('        bf WaitSwap\n        mov.l #PresentedFrames,r1','        bf WaitSwap\n'+hook+'        mov.l #PresentedFrames,r1',1);p.write_text(s)
p=Path('tools/build_32x.py');s=p.read_text().replace('len(data)<0x3f000','len(data)<=0x3f200');p.write_text(s)
p=Path('tools/build_mm_archive_packing.py');s=p.read_text().replace('0xDF000,0xF0000','0xDF200,0xF0000');p.write_text(s)
p=Path('sonic.asm');s=p.read_text().replace('if *>$DF000','if *>$DF200').replace('dcb.b $DF000-*','dcb.b $DF200-*');p.write_text(s)
