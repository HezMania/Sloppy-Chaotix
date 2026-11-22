from pathlib import Path
s=Path('tools/test_cttz_music.py').read_text().replace('CTTZ Electoria','Island Door Into Summer').replace('CTTZ_TEST_ROM','ISLAND_TEST_ROM').replace('cttz-','island-').replace('test-cttz-music','test-island-music').replace('Electoria','DoorIntoSummer').replace('electoria','door_into_summer').replace('0x600+act','0x700+act').replace('0xffd6,2','0xffde,0').replace('0x19','0x25').replace("((0x8b,'DoorIntoSummer',0x25),)","((0x8d,'DoorIntoSummer',0x25),)")
s=s.replace("romsymbols[f'Music{song+1:02X}']","romsymbols['MusicIslandEnd']")
s=s.replace('all_five_levels_start_door_into_summer','all_five_opening_sections_start_door_into_summer')
s=s.replace('unused CTTZ','unused Island').replace('CTTZ uses at most212 chunks','Island uses170 chunks')
Path('tools/test_island_music.py').write_text(s)
p=Path('artunc/Island Scenery/README.md');s=p.read_text().replace('existing Door Into Summer score and S1/S2 drums','original Door Into Summer score newly ported toS3K Music8D with S1/S2 drums');p.write_text(s)
