from pathlib import Path
p=Path('TEMPfolder/build_bbz_absolute_column6.py');s=p.read_text().replace(".replace('BBZ_TileRows1','BBZ_AbsoluteHeaders')", ".replace('BBZ_TileRows1','BBZ_AbsoluteHeaders').replace(' bne.w BBZ_StreamDictionaryColumnCompact',' beq.s @act0\\n jmp (BBZ_StreamDictionaryColumnCompact).l\\n@act0:')");p.write_text(s)
