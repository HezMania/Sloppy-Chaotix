from pathlib import Path
s=Path('tools/test_island_music.py').read_text().replace('ISLAND_TEST_ROM','WORLD_TEST_ROM').replace('island-test-hook','world-test-hook').replace('test-island-music','test-world-music').replace('island-','world-')
s=s.replace('for act in range(5):', 'for act in range(4):').replace("core.word(0xffde,0);core.word(0xfe10,0x700+act)","core.word(0xffe8,act*2);core.word(0xfe10,0x800)")
s=s.replace("assert tempo(core.snapshot())==0x25,('DoorIntoSummer selected',act)","expected_tempo=[0x35,0x28,0x08,0x35][act];assert tempo(core.snapshot())==expected_tempo,('World time score selected',act,tempo(core.snapshot()),expected_tempo)")
s=s.replace("for song,prefix,expected in ((0x8d,'DoorIntoSummer',0x25),):", "for song,prefix,expected in ((0x94,'Walkin',0x35),(0x95,'HyperHyper',0x28),(0x96,'EveningStar',0x08),(0x97,'Moonrise',0x35)):\n  core.word(0xffe8,(song-0x94)*2)")
s=s.replace("romsymbols['MusicIslandEnd']", "romsymbols[f'MusicWorld{song:02X}End']")
s=s.replace('all_five_opening_sections_start_door_into_summer=True','all_four_times_start_original_world_score=True').replace('DoorIntoSummer','World score').replace('door_into_summer','world_score').replace('wrong CTTZ music','wrong World music')
Path('tools/test_world_music.py').write_text(s)
