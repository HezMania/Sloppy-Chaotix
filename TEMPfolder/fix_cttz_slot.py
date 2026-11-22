from pathlib import Path
p=Path('tools/build_cttz_music.py');s=p.read_text().replace('0x8A','0x8B');p.write_text(s)
p=Path('_inc/CTTZ Scenery.asm');s=p.read_text().replace('moveq #bgm_CTTZ,d0','move.w #bgm_CTTZ,d0');p.write_text(s)
p=Path('sound/s3k/music/Mus8A - CTTZ.asm');assert p.read_text().startswith('; Generated local original CTTZ');p.unlink()
