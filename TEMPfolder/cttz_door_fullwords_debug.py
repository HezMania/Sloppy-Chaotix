from pathlib import Path
p=Path('tools/test_cttz_door_busy.py');s=p.read_text().replace('positions.append([frame,c.word(0xd010),c.word(0xd014),c.word(door+0x3e)])','positions.append([frame,c.word(0xd010),c.word(0xd014),c.word(door+0x3e),[hex(w)for w in accepted_models(state)]])');p.write_text(s)
