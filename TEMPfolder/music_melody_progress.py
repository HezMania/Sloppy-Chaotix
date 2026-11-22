from pathlib import Path
p=Path('tools/test_music_scratch.py');s=p.read_text().replace("melody.add(struct.unpack_from('<H',z,first+stride+3)[0]);assert", "melody.update((i,struct.unpack_from('<H',z,first+i*stride+3)[0])for i in range(1,6));assert");p.write_text(s)
