from pathlib import Path
for f in ('tools/test_world_scenery.py','tools/test_world_music.py'):
 p=Path(f);s=p.read_text().replace('c.word(0xffe8,time*2);','c.word(0xffe8,time*2);c.byte(0xffcf,time*2);').replace('core.word(0xffe8,act*2);','core.word(0xffe8,act*2);core.byte(0xffcf,act*2);');p.write_text(s)
