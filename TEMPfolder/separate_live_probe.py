from pathlib import Path
p=Path('TEMPfolder/probe_combi_live.py');s=p.read_text().replace(" print('TAGS'", " c.word(0xd4b0,1760);c.word(0xd4a0,0xff);c.word(0xd4a2,0xa3c4);c.run(4);c.save_frame(str(ROOT/'TEMPfolder/combi-live-separated.png'))\n print('TAGS'",1);p.write_text(s)
