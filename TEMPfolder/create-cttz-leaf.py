from pathlib import Path
p=Path('32x/mm-queue68k.asm');s=p.read_text().replace('Tail-only MM display ABI: A0/D7 preserved; Map_MMObjects only.','Tail-only Chaotix Techno Tower display ABI: A0/D7 preserved.\n; Map_CTTZObjects only; model0 carries the original arch overlap flag.').replace('Mars_QueueMMObject:','Mars_QueueCTTZObject:');s=s.replace('''        move.b obFrame(a0),d2
@modelReady:''','''        move.b obFrame(a0),d2
        bne.s @modelReady
        btst #3,obGfx+1(a0)
        bne.s @modelReady
        andi.w #$FBFF,d2
@modelReady:''');Path('32x/cttz-queue68k.asm').write_bytes(s.encode('ascii'))
