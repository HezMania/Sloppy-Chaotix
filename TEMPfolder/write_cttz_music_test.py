from pathlib import Path
s=Path('tools/test_mm_music.py').read_text().replace('MM Seascape','CTTZ Electoria').replace('MM_TEST_ROM','CTTZ_TEST_ROM').replace('mm-test-hook','cttz-test-hook').replace('mm-','cttz-').replace('test-mm-music','test-cttz-music').replace('Seascape','Electoria').replace('seascape','electoria').replace('0x500+act','0x600+act').replace('0x33','0x19').replace("((0x89,'Electoria',0x19),)","((0x8b,'Electoria',0x19),)")
s=s.replace("core.word(0xfe30,0);core.word(0xff84,0);core.word(0xfe10", "core.word(0xfe30,0);core.word(0xff84,0);core.word(0xffd6,2);core.word(0xfe10")
s=s.replace('unused MM','unused CTTZ').replace('actual MM uses at most126 chunks','CTTZ uses at most212 chunks').replace('wrongMMmusic','wrong CTTZ music')
Path('tools/test_cttz_music.py').write_text(s)
