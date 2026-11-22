from pathlib import Path
p=Path('tools/test_cttz_door_busy.py');s=p.read_text().replace('positions.append([frame,c.word(0xd010),c.word(0xd014),c.word(door+0x3e)])','positions.append([frame,c.word(0xd010),c.word(0xd014),c.word(door+0x3e),c.word(0xf590),[hex(c.word(0xc800+i*6+4))for i in range(min(c.word(0xf590),5))],phasebase])');p.write_text(s)
