from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text();a=s.index(' tst.w (World_CurrentMachine).w\n bne.w @hidden\n bra.w World_Display\n@hidden:');b=s.index('\nWorld_Sun:',a);s=s[:a]+''' ; Source visibility depends on the interactive Combi-Catcher controller,
 ; which is deliberately absent in this decorative-only adaptation.
 bra.w World_Display
'''+s[b:];p.write_text(s)
